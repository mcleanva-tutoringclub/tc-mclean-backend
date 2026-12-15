"""Compare the OLD migration criteria (migrationCriteria/) with the UPDATED ones (Updated_MigrationCriteria/).

    python Data_Migration/tools/compare_criteria.py

Reads EVERY CSV of the 3 workbooks (Developer Migration Guide, Final Monday Boards, Field Mapping) in both
folders and writes the differences — nothing is summarised away, every changed cell is listed:

  output/criteria_update/
    00_SUMMARY.md                     one page: per file + per board what changed (counts) and where to look
    01_files.csv                      every file: old / new / both, rows old → new, changed?
    02_board_columns.csv              B1–B5: one row per Monday column (old # / new #, status, every field change)
    03_board_column_field_changes.csv B1–B5: one row per changed FIELD of a column (old value → new value)
    04_board_setup_changes.csv        B1–B5 'BOARD SETUP' (groups, hidden, views, locked) lines added / removed
    05_row_changes.csv                every other tab: rows added / removed / changed (old text → new text)
    06_new_tabs.csv                   tabs that exist only in the updated version (every row)

The old folder is never changed.
"""
import csv
import difflib
import re
import sys
from collections import Counter
from pathlib import Path

MIGRATION = Path(__file__).resolve().parent.parent
OLD = MIGRATION / "migrationCriteria"
NEW = MIGRATION / "Updated_MigrationCriteria"
OUT = MIGRATION / "output" / "criteria_update"

GUIDE = "TC_McLean_Developer_Migration_Guide"
BOARDS = "TC_McLean_Final_Monday_Boards"
FIELD_OLD = "TC_McLean_Field_Mapping_Leads_Students_Families"
FIELD_NEW = "TC_McLean_Field_Mapping_Leads_Students_Families 2"

# Field Mapping tabs were exported with shorter file names in the updated version → pair them by hand.
FIELD_PAIRS = [
    ("Read Me.csv", "Read Me.csv"),
    ("1. Contacts → Monday.csv", "1. Contacts → Monday.csv"),
    ("2. Pipelines → Monday.csv", "2. Pipelines → M.csv"),
    ("Students → Monday.csv", "3. Students → Mo.csv"),
    ("4. New Fields.csv", "4. New Fields.csv"),
    ("New Board - Test Scores.csv", "5. New Board - T.csv"),
    ("6. New Board - College Planning.csv", "6. New Board - C.csv"),
    ("DOTHISFIRST!7. Open Questions.csv", "DOTHISFIRST!7. O.csv"),
]
B_TABS = ["B1 Leads.csv", "B1b Subitems.csv", "B2 Students.csv", "B3 Families.csv", "B4 Test Scores.csv",
          "B5 College.csv"]
B_FIELDS = ["type", "how", "labels", "settings", "source", "rule", "meaning", "views"]


def read(path):
    if not path or not path.exists():
        return []
    with open(path, encoding="utf-8-sig", newline="") as f:
        return [[c.replace("\r\n", "\n").strip() for c in r] for r in csv.reader(f)]


def norm_row(r):
    r = list(r)
    while r and not r[-1]:
        r.pop()
    return r


def row_text(r):
    return " | ".join(norm_row(r))


# ── B tabs: column by column ─────────────────────────────────────────────────
def read_b(path):
    cols, setup, in_setup = [], [], False
    for r in read(path)[3:]:
        if r and r[0] == "BOARD SETUP":
            in_setup = True
            continue
        if in_setup:
            t = " ".join(x for x in r if x).strip()
            if t:
                setup.append(t)
            continue
        if r and r[0].isdigit():
            r = r + [""] * (10 - len(r))
            cols.append({"n": int(r[0]), "name": r[1], "type": r[2], "how": r[3], "labels": r[4], "settings": r[5],
                         "source": r[6], "rule": r[7], "meaning": r[8], "views": r[9]})
    return cols, setup


def label_list(raw):
    sep = ";" if ";" in raw else "·"
    return [x.strip() for x in raw.split(sep) if x.strip()]


# Renames written in tab 10 CHANGE LOG (entries 1, 6, 13) — the ONLY renames; never guessed.
KNOWN_RENAMES = {
    "Next Touch": "Next Touch Type",
    "Next Steps Date": "Next Touch Date",
    "YTS Lender Denial?": "Financing Lender Denial",
    "Assessment Evaluation Price Quoted": "Evaluation Price Quoted",
    "Nickname Preferred Name / Phonetic": "Preferred Name / Phonetic",
}


def match_columns(old, new):
    """Pair old ↔ new columns: same name, or a rename listed in the change log. Everything else is ADDED / REMOVED."""
    pairs, used_old = {}, set()
    old_by_name = {c["name"]: c for c in old}
    new_names = {c["name"] for c in new}
    for c in new:
        if c["name"] in old_by_name:
            pairs[c["name"]] = old_by_name[c["name"]]
            used_old.add(c["name"])
    for o_name, n_name in KNOWN_RENAMES.items():
        if o_name in old_by_name and n_name in new_names and n_name not in pairs:
            pairs[n_name] = old_by_name[o_name]
            used_old.add(o_name)
    return pairs, [c for c in old if c["name"] not in used_old]


def compare_b(tab):
    old, old_setup = read_b(OLD / GUIDE / tab)
    new, new_setup = read_b(NEW / GUIDE / tab)
    pairs, removed = match_columns(old, new)
    col_rows, field_rows = [], []
    old_pos = {c["name"]: i for i, c in enumerate(old)}
    # order check on the columns present in both versions
    # MOVED = a column outside the longest common order of the columns present in both versions
    common_new = [c["name"] for c in new if c["name"] in pairs]
    common_old_order = sorted(common_new, key=lambda n: old_pos[pairs[n]["name"]])
    sm = difflib.SequenceMatcher(None, common_old_order, common_new, autojunk=False)
    in_order = {common_new[b.b + k] for b in sm.get_matching_blocks() for k in range(b.size)}
    moved = set(common_new) - in_order
    for c in new:
        o = pairs.get(c["name"])
        if not o:
            col_rows.append([tab, "", c["n"], "", c["name"], "ADDED", c["type"], c["how"], ""])
            continue
        changes = []
        if o["name"] != c["name"]:
            changes.append("name")
            field_rows.append([tab, o["n"], c["n"], c["name"], "name", o["name"], c["name"], ""])
        for f in B_FIELDS:
            if o[f] != c[f]:
                changes.append(f)
                extra = ""
                if f == "labels":
                    lo, ln = label_list(o[f]), label_list(c[f])
                    add = [x for x in ln if x not in lo]
                    rem = [x for x in lo if x not in ln]
                    extra = (f"+{len(add)} label(s): {' ; '.join(add)}" if add else "") + \
                            (f"  −{len(rem)} label(s): {' ; '.join(rem)}" if rem else "")
                field_rows.append([tab, o["n"], c["n"], c["name"], f, o[f], c[f], extra.strip()])
        status = "RENAMED" if o["name"] != c["name"] else ("CHANGED" if changes else "SAME")
        if c["name"] in moved:
            status += " + MOVED"
        col_rows.append([tab, o["n"], c["n"], o["name"], c["name"], status, c["type"], c["how"], ", ".join(changes)])
    for o in removed:
        col_rows.append([tab, o["n"], "", o["name"], "", "REMOVED", o["type"], o["how"], ""])
    setup_rows = [[tab, "REMOVED", x] for x in old_setup if x not in new_setup] + \
                 [[tab, "ADDED", x] for x in new_setup if x not in old_setup]
    stats = Counter(r[5].split(" +")[0] for r in col_rows)
    stats["MOVED"] = sum(1 for r in col_rows if "MOVED" in r[5])
    return col_rows, field_rows, setup_rows, {"old": len(old), "new": len(new), **stats}


# ── other tabs: row by row ───────────────────────────────────────────────────
def key_of(r):
    r = norm_row(r)
    return (r[0], r[1][:60]) if len(r) > 1 else (r[0] if r else "",)


def compare_rows(label, old_path, new_path):
    old = [norm_row(r) for r in read(old_path) if any(norm_row(r))]
    new = [norm_row(r) for r in read(new_path) if any(norm_row(r))]
    a, b = [row_text(r) for r in old], [row_text(r) for r in new]
    out = []
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        olds, news = list(range(i1, i2)), list(range(j1, j2))
        # pair changed rows by similarity so a small edit shows as CHANGED, not REMOVED + ADDED
        used = set()
        for j in news:
            best, score = None, 0.0
            for i in olds:
                if i in used:
                    continue
                s = difflib.SequenceMatcher(None, a[i], b[j]).ratio()
                if s > score:
                    best, score = i, s
            if best is not None and score >= 0.5:
                used.add(best)
                out.append([label, "CHANGED", best + 1, j + 1, a[best], b[j], diff_words(a[best], b[j])])
            else:
                out.append([label, "ADDED", "", j + 1, "", b[j], ""])
        for i in olds:
            if i not in used:
                out.append([label, "REMOVED", i + 1, "", a[i], "", ""])
    return out, len(old), len(new)


def diff_words(x, y):
    """Short list of the words removed / added (for reading the change quickly)."""
    xa, ya = re.findall(r"\S+", x), re.findall(r"\S+", y)
    rem, add = [], []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, xa, ya, autojunk=False).get_opcodes():
        if op in ("replace", "delete"):
            rem.append(" ".join(xa[i1:i2]))
        if op in ("replace", "insert"):
            add.append(" ".join(ya[j1:j2]))
    txt = ""
    if rem:
        txt += "− " + " ‖ ".join(rem)
    if add:
        txt += ("   " if txt else "") + "+ " + " ‖ ".join(add)
    return txt[:3000]


def write(name, header, rows):
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / name, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def main():
    files, row_changes, new_tabs = [], [], []
    col_rows, field_rows, setup_rows, b_stats = [], [], [], {}

    # file pairs of all 3 workbooks
    pairs = []
    old_g = {p.name for p in (OLD / GUIDE).glob("*.csv")}
    new_g = {p.name for p in (NEW / GUIDE).glob("*.csv")}
    for n in sorted(old_g | new_g):
        pairs.append(("Developer Migration Guide", OLD / GUIDE / n if n in old_g else None,
                      NEW / GUIDE / n if n in new_g else None, n))
    old_f = {p.name for p in (OLD / BOARDS).glob("*.csv")}
    new_f = {p.name for p in (NEW / BOARDS).glob("*.csv")}
    for n in sorted(old_f | new_f):
        pairs.append(("Final Monday Boards", OLD / BOARDS / n if n in old_f else None,
                      NEW / BOARDS / n if n in new_f else None, n))
    for o, n in FIELD_PAIRS:
        pairs.append(("Field Mapping", OLD / FIELD_OLD / o, NEW / FIELD_NEW / n, n))
    paired_new = {n for _, n in FIELD_PAIRS}
    for p in sorted((NEW / FIELD_NEW).glob("*.csv")):
        if p.name not in paired_new:
            pairs.append(("Field Mapping", None, p, p.name))

    for book, op, np_, name in pairs:
        label = f"{book} / {name}"
        if op is None or not op.exists():
            rows = [norm_row(r) for r in read(np_) if any(norm_row(r))]
            new_tabs += [[label, i + 1, row_text(r)] for i, r in enumerate(rows)]
            files.append([book, name, "NEW ONLY", "", len(rows), "new tab"])
            continue
        if np_ is None or not np_.exists():
            files.append([book, name, "OLD ONLY", len(read(op)), "", "tab removed"])
            continue
        if book == "Developer Migration Guide" and name in B_TABS:
            c, f, s, st = compare_b(name)
            col_rows += c
            field_rows += f
            setup_rows += s
            b_stats[name] = st
            files.append([book, name, "BOTH", st["old"], st["new"],
                          "columns: " + ", ".join(f"{k} {v}" for k, v in st.items() if k not in ("old", "new") and v)])
            continue
        ch, n_old, n_new = compare_rows(label, op, np_)
        row_changes += ch
        cnt = Counter(r[1] for r in ch)
        files.append([book, name, "BOTH", n_old, n_new,
                      ", ".join(f"{k} {v}" for k, v in sorted(cnt.items())) or "no change"])

    write("01_files.csv", ["workbook", "tab", "present in", "rows/columns old", "rows/columns new", "changes"], files)
    write("02_board_columns.csv", ["tab", "old #", "new #", "old name", "new name", "status", "new type", "new how",
                                   "fields changed"], col_rows)
    write("03_board_column_field_changes.csv", ["tab", "old #", "new #", "column (new name)", "field", "old value",
                                                "new value", "labels added / removed"], field_rows)
    write("04_board_setup_changes.csv", ["tab", "change", "BOARD SETUP line"], setup_rows)
    write("05_row_changes.csv", ["tab", "change", "old row", "new row", "old text", "new text", "words − / +"],
          row_changes)
    write("06_new_tabs.csv", ["tab", "row", "text"], new_tabs)

    # ── summary ──
    L = ["# Migration criteria: OLD (migrationCriteria/) vs UPDATED (Updated_MigrationCriteria/)", "",
         "Generated by `tools/compare_criteria.py`. Every difference is listed in the CSV files next to this one;",
         "this page only counts them. Guide version: **12/09/26 rev 9** (tab 10 CHANGE LOG has 53 entries).", "",
         "## Files", "", "| Workbook | Tab | In | Old | New | Changes |", "|---|---|---|---|---|---|"]
    L += [f"| {a} | {b} | {c} | {d} | {e} | {f} |" for a, b, c, d, e, f in files]
    L += ["", "## Board columns (B1–B5) — guide rows (incl. 'Updates (no column)' rows)", "",
          "| Tab | Old | New | Same | Changed | Renamed | Added | Removed | Moved |", "|---|---|---|---|---|---|---|---|---|"]
    for t, st in b_stats.items():
        L.append(f"| {t} | {st['old']} | {st['new']} | {st.get('SAME', 0)} | {st.get('CHANGED', 0)} | "
                 f"{st.get('RENAMED', 0)} | {st.get('ADDED', 0)} | {st.get('REMOVED', 0)} | {st.get('MOVED', 0)} |")
    L += ["", "## Columns added / removed / renamed", ""]
    for r in col_rows:
        if r[5].startswith(("ADDED", "REMOVED", "RENAMED")):
            L.append(f"- **{r[0]}** {r[5]}: " + (f"#{r[1]} '{r[3]}'" if r[3] else "") +
                     (" → " if r[3] and r[4] else "") + (f"#{r[2]} '{r[4]}'" if r[4] else "") + f" ({r[6]}, {r[7]})")
    L += ["", "## Type changes", ""]
    L += [f"- **{r[0]}** #{r[2]} '{r[3]}': {r[5]} → {r[6]}" for r in field_rows if r[4] == "type"]
    L += ["", "## Label changes", ""]
    L += [f"- **{r[0]}** #{r[2]} '{r[3]}': {r[7] or '(wording only)'}" for r in field_rows if r[4] == "labels"]
    L += ["", "## Field-change counts per tab", ""]
    fc = Counter((r[0], r[4]) for r in field_rows)
    for t in B_TABS:
        L.append(f"- {t}: " + ", ".join(f"{f} {fc[(t, f)]}" for f in ["name"] + B_FIELDS if fc[(t, f)]))
    L += ["", "## BOARD SETUP (groups / views / hidden / locks)", ""]
    L += [f"- **{t}** {c}: {x}" for t, c, x in setup_rows]
    (OUT / "00_SUMMARY.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"Written to {OUT}")
    for f in files:
        print(" ", " · ".join(str(x) for x in f))


if __name__ == "__main__":
    sys.exit(main())
