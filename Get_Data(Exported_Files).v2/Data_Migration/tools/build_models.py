"""Generate each board's model.py from the Developer Migration Guide (tabs B1–B5).

    python Data_Migration/tools/build_models.py

Every column, label, rule and view is copied EXACTLY from the guide CSVs in
migrationCriteria/TC_McLean_Developer_Migration_Guide/. Monday IDs (board_id,
group / view IDs, column_id) are kept: if a model.py already exists, every ID
already filled in is carried over (matched by name), so re-running after a
guide update never loses IDs.
"""
import ast
import csv
import pprint
import re
import sys
from pathlib import Path

MIGRATION_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(MIGRATION_DIR))
import config                                                     # noqa: E402

GUIDE_DIR = config.GUIDE_DIR                  # Updated_MigrationCriteria/TC_McLean_Developer_Migration_Guide
GUIDE_REL = GUIDE_DIR.relative_to(MIGRATION_DIR).as_posix()

BOARDS = [
    # (guide tab file, output model file, monday board name, kind)
    ("B1 Leads.csv", "Leads_Pipeline/model.py", "Leads Pipeline", "board"),
    ("B1b Subitems.csv", "Leads_Pipeline/model_subitems.py", "Leads Pipeline — Subitems", "subitems"),
    ("B2 Students.csv", "Student_Database/model.py", "Student Database", "board"),
    ("B3 Families.csv", "Family_Database/model.py", "Family Database", "board"),
    ("B4 Test Scores.csv", "Test_Scores/model.py", "Test Scores", "board"),
    ("B5 College.csv", "College_Planning/model.py", "College Planning", "board"),
]

# Guide 'Type' → Monday API column type (used by create_column / value formatting)
MONDAY_TYPE = {
    "Item name": "name", "Text": "text", "Long Text": "long_text", "Numbers": "numbers",
    "Status": "status", "Dropdown": "dropdown", "Date": "date", "Email": "email",
    "Phone": "phone", "Checkbox": "checkbox", "Link": "link", "People": "people",
    "Files": "file", "Mirror": "mirror", "Formula": "formula",
    "Connect Boards": "board_relation", "Subitems": "subtasks",
    "Updates (no column)": None,
}
# HOW values whose column is never written by the load
NOT_WRITTEN = {"MIRROR", "FORMULA", "EMPTY", "LINK", "UPDATES", "—"}


def option_lists():
    """Tab 11 OPTION LISTS → {'School': [221 labels], 'State': [66 labels]} in sheet order,
    'School district': {label: district}, 'Old school names': {old name lower: label} (Part A1b)."""
    out = {"School": [], "State": [], "School district": {}, "Old school names": {}}
    part = None
    for r in csv.reader(open(config.OPTION_LISTS_CSV, encoding="utf-8-sig", newline="")):
        r = [x.strip() for x in r] + [""] * 5
        if r[0].startswith("PART A1b"):
            part = "A1b"
        elif r[0].startswith("PART A1"):
            part = "A1"
        elif r[0].startswith("PART A2"):
            part = "A2"
        elif r[0].startswith("PART"):
            part = None
        if not r[0].isdigit():
            continue
        if part == "A1" and r[1] == "School":
            out["School"].append(r[2])
            if r[4]:
                out["School district"][r[2]] = r[4]
        elif part == "A2" and r[1] == "State":
            out["State"].append(r[2])
        elif part == "A1b" and r[1]:
            out["Old school names"][r[1].lower()] = r[2]
    return out


_OPTION_LISTS = None


def tab11(name):
    global _OPTION_LISTS
    if _OPTION_LISTS is None:
        _OPTION_LISTS = option_lists()
    return _OPTION_LISTS[name]


def parse_labels(raw):
    """Best-effort list of labels. The exact guide text is always kept in labels_raw."""
    raw = raw.strip()
    m = re.match(r"^Same labels as ([^:]+):\s*(.+)$", raw, re.S)        # 'Same labels as X: a; b; c' (rev 3)
    if m:
        return [x.strip() for x in m.group(2).split(";") if x.strip()], ""
    if not raw or raw.startswith(("Same labels as", "Every distinct", "Harrison", "Monday users")):
        return [], raw
    extra = ""
    m = re.search(r"\s*[—-]+\s*plus any other .*$", raw)
    if m:
        extra, raw = m.group(0).strip(" —-"), raw[:m.start()]
    if re.match(r"^The (SCHOOL|STATE) list in tab 11", raw):                 # tab 11 Part A1 / A2 (rev 2–4)
        return list(tab11("School" if "SCHOOL" in raw[:12] else "State")), extra
    if raw.startswith(("A-", "S-")):
        return [], extra
    sep = ";" if ";" in raw else "·"
    labels = [x.strip() for x in raw.split(sep) if x.strip()]
    if len(labels) == 1 and "+" in labels[0]:      # e.g. "United States + every other country…"
        return [labels[0].split("+")[0].strip()], labels[0].split("+", 1)[1].strip()
    return labels, extra


def read_tab(fname):
    rows = list(csv.reader(open(GUIDE_DIR / fname, encoding="utf-8", newline="")))
    columns, setup, in_setup = [], [], False
    for r in rows[3:]:
        if r and r[0].strip() == "BOARD SETUP":
            in_setup = True
            continue
        if in_setup:
            text = " ".join(x for x in r if x.strip()).strip()
            if text:
                setup.append(text)
            continue
        if not (r and r[0].strip().isdigit()):
            continue
        r = r + [""] * (10 - len(r))
        labels, labels_extra = parse_labels(r[4])
        views = [v.strip() for v in re.split(r"[;·]", r[9]) if v.strip()]
        # Step 2: 'Column descriptions only where a row's Settings give one' — always the end of Settings.
        md = re.search(r"\s*Column description \(exactly\):\s*'(.*)'\s*$", r[5], re.S)
        columns.append({
            "n": int(r[0]),
            "name": r[1],
            "column_id": None,                      # ← fill after the board is built (Step 4)
            "type": r[2],
            "monday_type": MONDAY_TYPE.get(r[2], "UNKNOWN"),
            "how": r[3],
            "written_by_load": r[3] not in NOT_WRITTEN,
            "labels": labels,
            "labels_extra": labels_extra,
            "labels_raw": r[4],
            "settings": r[5],
            "description": md.group(1) if md else "",
            "hidden": "Hidden" in r[5],
            "locked": "Lock (view-only)" in r[5],
            "source": r[6],
            "rule": r[7],
            "meaning": r[8],
            "views": views,
        })
    return columns, setup


def parse_groups(setup):
    for line in setup:
        if line.startswith("One group:"):
            return [line.split(":", 1)[1].strip().rstrip(".")]
        if line.startswith("Groups"):
            body = line.split(":", 1)[1]
            body = body.split(". ")[0] if ". " in body else body
            return [g.strip().rstrip(".") for g in body.split("·") if g.strip()]
    return []


def parse_views(setup):
    views = []
    for line in setup:
        m = re.match(r"^(\d+)\.\s+(.+?)\s+—\s+(.*)$", line)
        if m:
            views.append({"order": int(m.group(1)), "name": m.group(2), "view_id": None,
                          "default": "DEFAULT view" in m.group(3), "spec": m.group(3)})
    return views


def load_existing(path):
    """Return the IDs already filled in an existing model.py (by name)."""
    if not path.exists():
        return {}
    tree = ast.parse(path.read_text(encoding="utf-8"))
    values = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            try:
                values[node.targets[0].id] = ast.literal_eval(node.value)
            except ValueError:
                pass
    return values


def render(board_name, kind, fname, columns, setup, old):
    old_board = old.get("BOARD", {})
    old_cols = {c["name"]: c.get("column_id") for c in old.get("COLUMNS", [])}
    old_groups = old_board.get("groups", {})
    old_views = {v["name"]: v.get("view_id") for v in old_board.get("views", [])}
    for c in columns:
        c["column_id"] = old_cols.get(c["name"])
    views = parse_views(setup)
    for v in views:
        v["view_id"] = old_views.get(v["name"])
    board = {
        "name": board_name,
        "kind": kind,                               # 'board' or 'subitems'
        "board_id": old_board.get("board_id"),      # ← fill after the board is built
        "guide_tab": fname,
        "groups": {g: old_groups.get(g) for g in parse_groups(setup)},   # name → group_id
        "views": views,
        "setup": setup,
    }
    pp = lambda obj: pprint.pformat(obj, width=110, sort_dicts=False)
    counts = {}
    for c in columns:
        counts[c["how"]] = counts.get(c["how"], 0) + 1
    return f'''"""MODEL — {board_name}  (GENERATED from guide tab '{fname}' — do not retype)

Source of truth: {GUIDE_REL}/{fname}
Rebuild:         python Data_Migration/tools/build_models.py   (keeps filled-in IDs)

FILL IN after the boards exist in Monday (guide Step 4):
  BOARD["board_id"], BOARD["groups"][<name>], BOARD["views"][i]["view_id"],
  and every COLUMNS[i]["column_id"].  Never invent IDs — read them from Monday.

Column fields: n · name (exact) · column_id · type (guide) · monday_type (API) · how · description ·
  written_by_load · labels / labels_extra / labels_raw · settings · hidden · locked ·
  source · rule (guide 'What to do') · meaning · views
Columns: {len(columns)}  ·  HOW counts: {counts}
"""

BOARD = {pp(board)}

COLUMNS = {pp(columns)}


def column(name):
    """Return the column dict with this exact Monday column name."""
    for c in COLUMNS:
        if c["name"] == name:
            return c
    raise KeyError(f"{{name!r}} is not a column of {board_name!r}")


def missing_ids():
    """List what still has no Monday ID (board, groups, views, written columns)."""
    out = [] if BOARD["board_id"] else ["board_id"]
    out += [f"group:{{g}}" for g, gid in BOARD["groups"].items() if not gid]
    out += [f"view:{{v['name']}}" for v in BOARD["views"] if not v["view_id"]]
    out += [f"column:{{c['name']}}" for c in COLUMNS if c["monday_type"] and not c["column_id"]]
    return out
'''


def update_ids(model_rel_path, board_id=None, groups=None, views=None, columns=None, clear=False):
    """Write Monday IDs into a model.py (re-rendered from the guide, so rules never change).
    groups / views / columns: {exact name: id}. clear=True wipes all IDs first (board was deleted)."""
    for fname, out, board_name, kind in BOARDS:
        if out != model_rel_path:
            continue
        path = MIGRATION_DIR / out
        old = {} if clear else load_existing(path)
        old.setdefault("BOARD", {})
        old.setdefault("COLUMNS", [])
        if board_id is not None:
            old["BOARD"]["board_id"] = board_id
        if groups:
            old["BOARD"].setdefault("groups", {}).update(groups)
        if views:
            vs = {v["name"]: v for v in old["BOARD"].get("views", [])}
            for name, vid in views.items():
                vs.setdefault(name, {"name": name})["view_id"] = vid
            old["BOARD"]["views"] = list(vs.values())
        if columns:
            cols = {c["name"]: c for c in old["COLUMNS"]}
            for name, cid in columns.items():
                cols.setdefault(name, {"name": name})["column_id"] = cid
            old["COLUMNS"] = list(cols.values())
        columns_g, setup = read_tab(fname)
        path.write_text(render(board_name, kind, fname, columns_g, setup, old), encoding="utf-8")
        return
    raise KeyError(f"Unknown model {model_rel_path!r}")


def main():
    for fname, out, board_name, kind in BOARDS:
        path = MIGRATION_DIR / out
        path.parent.mkdir(parents=True, exist_ok=True)
        columns, setup = read_tab(fname)
        text = render(board_name, kind, fname, columns, setup, load_existing(path))
        path.write_text(text, encoding="utf-8")
        print(f"{out}: {len(columns)} columns")


if __name__ == "__main__":
    main()
