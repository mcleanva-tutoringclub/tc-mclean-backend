"""SCHEMA CHECK — every record of the 3 exports against the column schema (.claude/schema/, tools/build_schema.py).

    python Data_Migration/tools/schema_check.py            (offline; reads the input exports + output/item_map.csv)

For each checked column (see .claude/schema/README.md) every non-blank cell is classified (core/schema.py):
COLUMN_MISMATCH (value of another column: a school in 'Grade Level', a district in 'School Name', a marketing source
in 'School District' …), PERSON_NAME, NOT_IN_SCHEMA. Nothing is changed in the data (rule 4); the loader still
applies C12 to these values (blank + Legacy Note + UNKNOWN_VALUE).

Output (output/schema_check/):
  flagged_cells.csv  — one row per flagged cell: record, column, value, problem, where it belongs, the Monday item(s)
                       it was loaded into (if loaded) → the list of items to correct in Monday later
  summary.md         — counts per column and problem, and the flagged items already in Monday
"""
import csv
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import config                                                       # noqa: E402
from core import schema                                             # noqa: E402
from core.families import build_families                            # noqa: E402
from core.readers import read_all                                   # noqa: E402

OUT = config.OUTPUT_DIR / "schema_check"
ITEM_MAP = config.OUTPUT_DIR / "item_map.csv"
TC_ITEMS = config.OUTPUT_DIR / "test_cases_items.csv"


def rows(p):
    return list(csv.DictReader(open(p, encoding="utf-8-sig"))) if p.exists() else []


def s(x):
    return "" if x is None or str(x) == "nan" else str(x).strip()


def main():
    data = read_all()
    people = []
    for f, a, b in (("Students", "First Name", "Last Name"), ("Contacts", "First Name", "Last Name")):
        df = data[f]
        if a in df.columns and b in df.columns:
            people += [f"{s(x)} {s(y)}" for x, y in zip(df[a], df[b])]
    people += schema.schemas()["staff"]["values"]
    schema.set_people(people)

    # where each record went in Monday (item_map: board, item_id, file, ontraport_id)
    loaded = defaultdict(list)
    for r in rows(ITEM_MAP):
        if r["board"] not in ("UPDATES", "LINKS"):
            loaded[(r["file"], r["ontraport_id"])].append((r["board"], r["item_id"]))
    fams = build_families(data)
    lead_of_pipe = {}
    for cid, fam in fams.families.items():
        for p in fam.pipelines:
            lead_of_pipe[s(p.get("ID"))] = cid
    new_ids = {r["item_id"] for r in rows(TC_ITEMS)}

    def where(file, rid):
        its = list(loaded.get((file, rid), []))
        if file == "Pipelines" and not its and rid in lead_of_pipe:          # a pipeline lives on its family's item
            its = [(b, i) for b, i in loaded.get(("Contacts", lead_of_pipe[rid]), []) if b == "Leads Pipeline"]
        return its

    def who(file, r):
        if file == "Pipelines":
            return s(r.get("Name")) or s(r.get("Contact")) or ""
        return f"{s(r.get('First Name'))} {s(r.get('Last Name'))}".strip()

    flagged = []
    checked = Counter()
    for key, sch in schema.schemas().items():
        for c in sch["checked_columns"]:
            df = data.get(c["file"])
            if df is None or c["column"] not in df.columns:
                continue
            for r in df.to_dict("records"):
                val = s(r.get(c["column"]))
                if not val:
                    continue
                checked[(c["file"], c["column"])] += 1
                v = schema.check(key, val, c["mode"])
                if v.ok:
                    continue
                rid = s(r.get("ID"))
                its = where(c["file"], rid)
                flagged.append({
                    "file": c["file"], "ontraport_id": rid, "record": who(c["file"], r),
                    "column": c["column"], "value": val, "expected": sch["name"], "problem": v.problem,
                    "belongs_to": " / ".join(v.looks_like),
                    "in_monday": "; ".join(f"{b} {i}" for b, i in its) or "not loaded yet",
                    "load": ("NEW (16 test cases)" if any(i in new_ids for _b, i in its) else "PREVIOUS test load")
                    if its else "",
                    "at_load": "blank + Legacy Note + UNKNOWN_VALUE (C12)" if c["mode"] == "strict" else
                               "text kept as is (free-text column)",
                    "later_in_monday": (f"put the value in '{v.looks_like[0]}' if that is right, then set the correct "
                                        f"{sch['name']}" if v.problem == "COLUMN_MISMATCH" else
                                        f"set the correct {sch['name']} (ask Bilal / Michelle)"),
                })

    OUT.mkdir(parents=True, exist_ok=True)
    cols = ["file", "ontraport_id", "record", "column", "value", "expected", "problem", "belongs_to", "in_monday",
            "load", "at_load", "later_in_monday"]
    with open(OUT / "flagged_cells.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(flagged)

    by = Counter((r["file"], r["column"], r["problem"]) for r in flagged)
    L = ["# Schema check — cells that do not hold their column's kind of value", "",
         f"Generated {datetime.now():%m/%d/%Y %H:%M} by `Data_Migration/tools/schema_check.py` from the input "
         f"exports and the schema folder `.claude/schema/`. Full list: `flagged_cells.csv` ({len(flagged)} cells).", "",
         "| Ontraport column | Cells checked | COLUMN_MISMATCH | PERSON_NAME | NOT_IN_SCHEMA |", "|---|---|---|---|---|"]
    for (f, c), n in sorted(checked.items()):
        L.append(f"| {f} · {c} | {n} | {by[(f, c, 'COLUMN_MISMATCH')]} | {by[(f, c, 'PERSON_NAME')]} | "
                 f"{by[(f, c, 'NOT_IN_SCHEMA')]} |")
    L += ["", "## Flagged cells already in Monday (items to correct later)", "",
          "| Load | Record | Column | Value | Problem | Monday item(s) |", "|---|---|---|---|---|---|"]
    for r in sorted((r for r in flagged if r["load"]), key=lambda r: (r["load"], r["file"], int(r["ontraport_id"] or 0))):
        L.append(f"| {r['load']} | {r['file']} {r['ontraport_id']} {r['record']} | {r['column']} | {r['value']} | "
                 f"{r['problem']}{(': ' + r['belongs_to']) if r['belongs_to'] else ''} | {r['in_monday']} |")
    (OUT / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"→ {OUT}  {len(flagged)} flagged cells · " +
          " · ".join(f"{k} {v}" for k, v in Counter(r['problem'] for r in flagged).items()) +
          f" · in Monday: {sum(1 for r in flagged if r['load'])}")


if __name__ == "__main__":
    main()
