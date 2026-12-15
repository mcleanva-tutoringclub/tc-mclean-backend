"""BOARD COLUMN VALIDATION — the Monday boards must hold EXACTLY the columns of the Developer Migration Guide.

    python -m unittest discover -s Data_Migration/tests -v          (from the project root)
    python Data_Migration/tests/test_board_columns.py                (same, plus a readable report)

Source of truth = the guide CSV tabs themselves (B1 Leads, B1b Subitems, B2 Students, B3 Families, B4 Test Scores,
B5 College) — NOT model.py, so a wrong model can't hide a wrong board. Monday is read live with GraphQL queries
(read-only: no mutations). The API token is loaded by config.py from .env; it is never printed.

For every board (and the Leads subitems board) it checks:
  1. COUNT     Monday column count == guide column count (guide rows minus 'Updates (no column)')
  2. MISSING   every guide column exists in Monday with its exact name
  3. EXTRA     Monday has NO column the guide doesn't list (no extra / default / leftover columns)
  4. DUPLICATE no column title appears twice
  5. TYPE      each column's Monday type == the guide's Type (column 3)
  6. ORDER     columns are in the guide's left → right order
  7. LEGACY    every hidden legacy column (Settings 'Hidden', and core/legacy_spec.LEGACY_COLUMNS) exists
  8. HIDEPANEL the number Monday shows in 'Hide → All columns N selected' == what the guide implies.
               Monday counts there: item columns WITHOUT the item name and WITHOUT the Subitems column, PLUS every
               subitem column except the subitem name. Guide: Leads 143-1+19 = 161 · Students 131 · Families 52 ·
               Test Scores 176 · College 60.
"""
import csv
import sys
import unittest
from pathlib import Path

MIGRATION = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(MIGRATION))

from core.legacy_spec import LEGACY_COLUMNS                         # noqa: E402
from core.monday_api import MondayAPI                               # noqa: E402
from tools.monday_setup import load_model                           # noqa: E402

import config                                                        # noqa: E402
GUIDE = config.GUIDE_DIR                     # Updated_MigrationCriteria (guide 12/09/26 rev 9)

# board → (guide tab, model.py that holds the board id — used ONLY to find the board in Monday)
BOARDS = {
    "Leads Pipeline": ("B1 Leads.csv", "Leads_Pipeline/model.py"),
    "Leads Pipeline — Subitems": ("B1b Subitems.csv", "Leads_Pipeline/model_subitems.py"),
    "Student Database": ("B2 Students.csv", "Student_Database/model.py"),
    "Family Database": ("B3 Families.csv", "Family_Database/model.py"),
    "Test Scores": ("B4 Test Scores.csv", "Test_Scores/model.py"),
    "College Planning": ("B5 College.csv", "College_Planning/model.py"),
}

# guide Type (column 3) → Monday API column type
TYPE_MAP = {
    "Item name": "name", "Text": "text", "Long Text": "long_text", "Numbers": "numbers", "Status": "status",
    "Dropdown": "dropdown", "Date": "date", "Email": "email", "Phone": "phone", "Checkbox": "checkbox",
    "Link": "link", "People": "people", "Mirror": "mirror", "Formula": "formula",
    "Connect Boards": "board_relation", "Subitems": "subtasks", "Files": "file",
}
NOT_A_COLUMN = {"Updates (no column)"}


def guide_columns(tab):
    """[(#, exact name, guide type, hidden?)] from a B tab, in order; the Updates row is not a column."""
    out = []
    with open(GUIDE / tab, encoding="utf-8-sig", newline="") as f:
        for r in csv.reader(f):
            if len(r) < 6 or not r[0].strip().isdigit():
                continue
            if r[2].strip() in NOT_A_COLUMN:
                continue
            out.append((int(r[0]), r[1].strip(), r[2].strip(), "Hidden" in r[5]))
    return out


_api, _live = None, {}


def hide_panel_count(columns, sub_columns):
    """What Monday's Hide panel shows as 'All columns N selected'."""
    return (sum(1 for _i, _t, typ in columns if typ not in ("name", "subtasks"))
            + sum(1 for _i, _t, typ in sub_columns if typ != "name"))


def guide_hide_panel(board):
    g = [(None, n, TYPE_MAP.get(t)) for _no, n, t, _h in guide_columns(BOARDS[board][0])]
    sub = ([(None, n, TYPE_MAP.get(t)) for _no, n, t, _h in guide_columns(BOARDS["Leads Pipeline — Subitems"][0])]
           if any(x[2] == "subtasks" for x in g) else [])
    return hide_panel_count(g, sub)


def live_subitem_columns(board):
    """Columns of the subitems board behind the board's Subitems column (empty if it has none)."""
    import json
    for cid, _title, typ in live_columns(board):
        if typ != "subtasks":
            continue
        s = _api.query(f"query {{ boards(ids: [{int(load_model(BOARDS[board][1]).BOARD['board_id'])}]) "
                       f"{{ columns(ids: [{json.dumps(cid)}]) {{ settings_str }} }} }}")
        ids = json.loads(s["boards"][0]["columns"][0]["settings_str"] or "{}").get("boardIds") or []
        if ids:
            cols = _api.query(f"query {{ boards(ids: [{int(ids[0])}]) {{ columns {{ id title type }} }} }}")
            return [(c["id"], c["title"], c["type"]) for c in cols["boards"][0]["columns"]]
    return []


def live_columns(board):
    """[(id, title, type)] of the board in Monday, in board order (GraphQL query, read-only)."""
    global _api
    if board not in _live:
        _api = _api or MondayAPI(dry_run=False)
        bid = load_model(BOARDS[board][1]).BOARD["board_id"]
        if not bid:
            raise unittest.SkipTest(f"{board}: no board_id in model.py — board not built on this account")
        data = _api.query(f"query {{ boards(ids: [{int(bid)}]) {{ id name columns {{ id title type }} }} }}")
        if not data.get("boards"):
            raise AssertionError(f"{board}: board {bid} not found in Monday")
        _live[board] = [(c["id"], c["title"].strip(), c["type"]) for c in data["boards"][0]["columns"]]
    return _live[board]


def compare(board):
    """All differences for one board, as a dict of lists (empty lists = board matches the guide)."""
    g = guide_columns(BOARDS[board][0])
    m = live_columns(board)
    g_names = [x[1] for x in g]
    m_names = [x[1] for x in m]
    m_by = {}
    for cid, title, typ in m:
        m_by.setdefault(title, []).append((cid, typ))
    diff = {
        "count": [] if len(g) == len(m) else [f"guide {len(g)} columns, Monday {len(m)}"],
        "missing": [f"#{n} {name!r} ({typ})" for n, name, typ, _h in g if name not in m_by],
        "extra": [f"{title!r} (type {typ}, id {cid})" for cid, title, typ in m if title not in g_names],
        "duplicate": [f"{t!r} ×{len(v)}" for t, v in m_by.items() if len(v) > 1],
        "type": [],
        "order": [],
        "legacy": [],
        "hidepanel": [],
    }
    if board != "Leads Pipeline — Subitems":
        want, got = guide_hide_panel(board), hide_panel_count(m, live_subitem_columns(board))
        if want != got:
            diff["hidepanel"] = [f"Monday Hide panel shows {got}, guide implies {want}"]
    for n, name, typ, _h in g:
        want = TYPE_MAP.get(typ)
        if want is None:
            diff["type"].append(f"#{n} {name!r}: guide type {typ!r} has no Monday mapping in this test")
        elif name in m_by and m_by[name][0][1] != want:
            diff["type"].append(f"#{n} {name!r}: guide {typ} → expect {want}, Monday has {m_by[name][0][1]}")
    common_g = [x for x in g_names if x in m_by]
    common_m = [x for x in m_names if x in set(g_names)]
    for i, (a, b) in enumerate(zip(common_g, common_m)):
        if a != b:
            diff["order"].append(f"position {i + 1}: guide {a!r}, Monday {b!r}")
            break
    legacy = {name for _n, name, _t, hidden in g if hidden}
    legacy |= {x[0] for x in LEGACY_COLUMNS.get(board, [])}
    diff["legacy"] = [f"{x!r}" for x in sorted(legacy) if x not in m_by]
    return diff


class BoardColumnsMatchGuide(unittest.TestCase):
    """One test per board per check, so the report says exactly what is wrong where."""


def _make(board, check):
    def test(self):
        problems = compare(board)[check]
        self.assertEqual(problems, [], f"{board} — {check.upper()}:\n  " + "\n  ".join(problems))
    test.__doc__ = f"{board}: {check}"
    return test


for _b in BOARDS:
    for _c in ("count", "missing", "extra", "duplicate", "type", "order", "legacy", "hidepanel"):
        setattr(BoardColumnsMatchGuide, f"test_{_b.split()[0].lower()}_{'sub_' if 'Subitems' in _b else ''}{_c}",
                _make(_b, _c))


def guide_rows(tab):
    """All numbered guide rows (#1…#N), including the 'Updates (no column)' row."""
    with open(GUIDE / tab, encoding="utf-8-sig", newline="") as f:
        return [r for r in csv.reader(f) if len(r) > 2 and r[0].strip().isdigit()]


def report():
    """Readable summary per board + output/column_check.csv (guide # ↔ Monday position, one row per column)."""
    print("Guide vs Monday — columns per board\n")
    rows = []
    for board, (tab, _m) in BOARDS.items():
        g, m = guide_columns(tab), live_columns(board)
        allrows = guide_rows(tab)
        notcol = [f"#{r[0]} {r[1]}" for r in allrows if r[2].strip() in NOT_A_COLUMN]
        d = compare(board)
        bad = {k: v for k, v in d.items() if v}
        print(f"{'OK  ' if not bad else 'FAIL'} {board:<26} guide rows #1–#{len(allrows):<3} → columns {len(g):>3}"
              f" · Monday {len(m):>3} · hidden/legacy {sum(1 for x in g if x[3])}"
              + ("" if board.endswith("Subitems") else
                 f" · Hide panel: guide {guide_hide_panel(board)} / Monday {hide_panel_count(m, live_subitem_columns(board))}")
              + (f"   (not a column: {', '.join(notcol)})" if notcol else ""))
        pos = {title: i + 1 for i, (_id, title, _t) in enumerate(m)}
        for n, name, typ, hidden in g:
            rows.append({"board": board, "guide_no": n, "column": name, "guide_type": typ,
                         "hidden": "yes" if hidden else "", "monday_position": pos.get(name, ""),
                         "status": "ok" if name in pos else "MISSING"})
        names = {x[1] for x in g}
        for i, (_cid, title, typ) in enumerate(m):
            if title not in names:
                rows.append({"board": board, "guide_no": "", "column": title, "guide_type": typ, "hidden": "",
                             "monday_position": i + 1, "status": "EXTRA (not in guide)"})
        for k, v in bad.items():
            for line in v:
                print(f"       {k.upper():<9} {line}")
    out = MIGRATION / "output" / "column_check.csv"
    out.parent.mkdir(exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"\nPer-column list (guide # ↔ Monday position) → {out}\n")


if __name__ == "__main__":
    report()
    unittest.main(verbosity=1)
