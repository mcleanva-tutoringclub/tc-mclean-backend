"""ID REGISTER — every Account ID (A-…) and Student ID (S-…) the migration assigns (rule C14), in counter order.

    python Data_Migration/tools/id_register.py   → output/id_register.csv + output/id_register.md

The counter is NOT stored anywhere: each run numbers ALL records of the export by date (earliest = 000001), exactly
as core/ids.py does for the load. So a record keeps the same ID whether it is loaded in a TEST sample or in the full
run. Columns: counter, ID, which date set the order, the Ontraport record(s), and — if already loaded — the Monday item.
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import config                                                       # noqa: E402
from core import ids                                                # noqa: E402
from core.families import build_families                            # noqa: E402
from core.readers import read_all                                   # noqa: E402
from core.rules import to_date                                      # noqa: E402

OUT_CSV = config.OUTPUT_DIR / "id_register.csv"
OUT_MD = config.OUTPUT_DIR / "id_register.md"
FIELDS = ["counter", "id", "kind", "order_date", "order_basis", "name", "ontraport_file", "ontraport_id",
          "pipeline_ids", "student_ids", "loaded_monday_board", "loaded_monday_item_id"]


def main():
    fams = build_families(read_all())
    acc, created = ids.account_ids(fams)
    sid = ids.student_ids(fams)
    imap = {}
    p = config.OUTPUT_DIR / "item_map.csv"
    if p.exists():
        for r in csv.DictReader(open(p, encoding="utf-8-sig")):
            imap.setdefault((r["file"], r["ontraport_id"], r["board"]), r["item_id"])

    rows = []
    for kind, key, obj in ids.leads_items(fams):
        if kind == "family":
            c = obj.contact
            name = c.get("Name") or f"{c.get('First Name', '')} {c.get('Last Name', '')}".strip()
            file, oid = "Contacts", key
            pids = ", ".join(str(x["ID"]) for x in obj.pipelines)
            sids = ", ".join(str(x["ID"]) for x in obj.students)
        else:
            name, file, oid = obj.item_name, obj.file, obj.record_id
            pids = oid if file == "Pipelines" else ""
            sids = oid if file == "Students" else ""
        item = imap.get((file, str(oid), "Leads Pipeline"), "")
        d = created.get(key)
        rows.append({"id": acc[key], "kind": "Account ID (Leads item)" + ("" if kind == "family" else " — orphan C19"),
                     "order_date": d.strftime("%m/%d/%Y") if d else "(no date → end)",
                     "order_basis": "Lead Created Date (B1 #16)", "name": name, "ontraport_file": file,
                     "ontraport_id": oid, "pipeline_ids": pids, "student_ids": sids,
                     "loaded_monday_board": "Leads Pipeline" if item else "", "loaded_monday_item_id": item})
    studs = {str(s["ID"]): s for f in fams.families.values() for s in f.students}
    studs.update({str(o.row["ID"]): o.row for o in fams.orphans if o.file == "Students"})
    for st_id, s_code in sid.items():
        s = studs[str(st_id)]
        d = to_date(s.get("Enrolled")) or to_date(s.get("First Day"))
        item = imap.get(("Students", str(st_id), "Student Database"), "")
        rows.append({"id": s_code, "kind": "Student ID (Student Database item)",
                     "order_date": d.strftime("%m/%d/%Y") if d else "(no date → end)",
                     "order_basis": "Enrolled, else First Day (C14)",
                     "name": f"{s.get('First Name', '')} {s.get('Last Name', '')}".strip(), "ontraport_file": "Students",
                     "ontraport_id": st_id, "pipeline_ids": "", "student_ids": st_id,
                     "loaded_monday_board": "Student Database" if item else "", "loaded_monday_item_id": item})
    rows.sort(key=lambda r: (r["id"][0], r["id"]))
    for r in rows:
        r["counter"] = int(r["id"][2:])
    with open(OUT_CSV, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

    a = [r for r in rows if r["id"].startswith("A-")]
    s = [r for r in rows if r["id"].startswith("S-")]
    la, ls = [r for r in a if r["loaded_monday_item_id"]], [r for r in s if r["loaded_monday_item_id"]]
    L = ["# ID register (rule C14) — the counter the migration uses", "",
         "No counter is stored: every run numbers ALL records of the export by date, earliest = 000001. A record keeps",
         "the same ID in a TEST sample and in the full run (re-numbering happens only if the export itself changes).",
         "Full list: `id_register.csv` (same folder).", "",
         "| Counter | Range | Ordered by | Already loaded (TEST) |", "|---|---|---|---|",
         f"| Account IDs | {a[0]['id']} … {a[-1]['id']} ({len(a)}) | Lead Created Date; orphans after families on the same date "
         f"| {len(la)} |",
         f"| Student IDs | {s[0]['id']} … {s[-1]['id']} ({len(s)}) | Enrolled, else First Day | {len(ls)} |", "",
         "## First 5 of each counter", "", "| ID | Date | Name | Ontraport | Loaded item |", "|---|---|---|---|---|"]
    for r in a[:5] + s[:5]:
        L.append(f"| {r['id']} | {r['order_date']} | {r['name']} | {r['ontraport_file']} {r['ontraport_id']} | "
                 f"{r['loaded_monday_item_id'] or '—'} |")
    L += ["", "## IDs already loaded in TEST", "", "| ID | Date | Name | Ontraport | Monday board | Item |",
          "|---|---|---|---|---|---|"]
    for r in la + ls:
        L.append(f"| {r['id']} | {r['order_date']} | {r['name']} | {r['ontraport_file']} {r['ontraport_id']} | "
                 f"{r['loaded_monday_board']} | {r['loaded_monday_item_id']} |")
    OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"→ {OUT_CSV}\n→ {OUT_MD}\nAccount IDs {len(a)} ({len(la)} loaded) · Student IDs {len(s)} ({len(ls)} loaded)")


if __name__ == "__main__":
    main()
