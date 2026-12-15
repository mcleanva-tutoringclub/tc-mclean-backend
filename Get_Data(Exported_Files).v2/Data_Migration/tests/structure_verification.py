"""STRUCTURE VERIFICATION — is every Monday board built EXACTLY as the Developer Migration Guide says?

    python Data_Migration/tests/structure_verification.py           → STRUCTURE_VERIFICATION.md (project root)
                                                                      + Data_Migration/output/structure_check/columns.csv
    python Data_Migration/tests/structure_verification.py --strict  (exit code 1 when anything differs)
    Also step 0 of tools/pipeline.py.

Source of truth = the guide CSV tabs in Updated_MigrationCriteria/TC_McLean_Developer_Migration_Guide (rev 9),
read fresh every run (tools/build_models.read_tab), NOT model.py, so a wrong model cannot hide a wrong board.
model.py is used ONLY to find each board id. Monday is read with GraphQL queries — read-only, no mutations.
The API token is loaded by config.py from .env and never printed.

Checks per board (guide tab 1 rule 2: "Exact names — boards, columns, labels exactly as written, same order"):
  BOARD      board name exact
  COLUMNS    count · missing · extra (not in guide) · duplicate titles · exact title
  ORDER      Monday position of every column == guide # order (column 1, 2, 3 … in the same place)
  TYPE       Monday type == guide Type (column 3)
  LABELS     Status / Dropdown labels == guide 'Labels (exact)' (column 5): none missing, same order, no extra
             label unless the guide allows export values ('plus any other…' / 'Every distinct…' → compared with
             output/label_plan.csv); Dropdown 'One choice' / 'Several choices allowed'
  LINK       Connect Boards column points to the board the guide names (tab 5 K1–K6); two-way pairs have their
             partner column on the other board pointing back; one-way (K3) has none
  MIRROR     'Mirror: through <link> show <column>' — uses that link column and shows that column of the linked board
  FORMULA    Monday formula (column ids turned back into names) == the guide formula, character for character
  DESCRIPTION column description == the guide's 'Column description (exactly)'; none where the guide gives none
  GROUPS     group names and order == BOARD SETUP 'Groups'; no leftover default group
  VIEWS      view names and order == BOARD SETUP 'VIEWS'
  MANUAL     what the API cannot read (view filters/sorts/hidden columns, locked columns) is listed to check by eye.
"""
import csv
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

MIGRATION = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(MIGRATION))

import config                                                        # noqa: E402
from core.monday_api import MondayAPI                               # noqa: E402
from tools.build_models import BOARDS as GUIDE_BOARDS, parse_groups, parse_views, read_tab   # noqa: E402
from tools.monday_setup import load_model                           # noqa: E402

OUT_MD = config.PROJECT_DIR / "STRUCTURE_VERIFICATION.md"
OUT_DIR = MIGRATION / "output" / "structure_check"
LABEL_PLAN = MIGRATION / "output" / "label_plan.csv"
GUIDE_LINK = "Data_Migration/Updated_MigrationCriteria/TC_McLean_Developer_Migration_Guide"

TYPE_MAP = {
    "Item name": "name", "Text": "text", "Long Text": "long_text", "Numbers": "numbers", "Status": "status",
    "Dropdown": "dropdown", "Date": "date", "Email": "email", "Phone": "phone", "Checkbox": "checkbox",
    "Link": "link", "People": "people", "Mirror": "mirror", "Formula": "formula",
    "Connect Boards": "board_relation", "Subitems": "subtasks", "Files": "file",
}
NOT_A_COLUMN = {"Updates (no column)"}
SUB = "Leads Pipeline — Subitems"
EXTRA_OK = ("plus any other", "every distinct", "every other", "any other value", "until you have it")
ICON = {"OK": "✅", "FAIL": "❌", "WARN": "⚠️", "INFO": "ℹ️"}


# ── guide ───────────────────────────────────────────────────────────────────────────────────────────────
def guide():
    """{board: {"tab", "model", "columns", "groups", "views"}} read fresh from the guide CSVs."""
    out = {}
    for tab, model_rel, name, kind in GUIDE_BOARDS:
        cols, setup = read_tab(tab)
        cols = [c for c in cols if c["type"] not in NOT_A_COLUMN]
        out[name] = {"tab": tab, "model": model_rel, "kind": kind, "columns": cols,
                     "groups": parse_groups(setup) if kind == "board" else [],
                     "views": [v["name"] for v in parse_views(setup)] if kind == "board" else []}
    return out


def guide_labels(board_cols, c):
    """(labels in guide order, extras allowed?) — resolves 'Same labels as <column>'."""
    raw = c["labels_raw"].strip()
    extra = bool(c["labels_extra"]) or raw.lower().startswith("every distinct") or \
        any(w in raw.lower() for w in EXTRA_OK)
    labels = list(c["labels"])
    m = re.match(r"^Same labels as '?([^':]+?)'?(?:\s*\(.*?\))?\s*$", raw)
    if not labels and m:
        src = next((x for x in board_cols if x["name"] == m.group(1).strip()), None)
        if src:
            labels, ex2 = list(src["labels"]), bool(src["labels_extra"])
            extra = extra or ex2
    return labels, extra


def link_plan(G):
    """Every guide link column → (target board, pair K-id or None, two_way)."""
    pair_owner = {}                                           # 'K1' → board whose row says '(pair K1)'
    for b, g in G.items():
        for c in g["columns"]:
            for k in re.findall(r"pair (K\d)", c["settings"]):
                pair_owner[k] = (b, c["name"])
    names = set(G)
    plan = {}
    for b, g in G.items():
        for c in g["columns"]:
            if c["type"] != "Connect Boards":
                continue
            s = c["settings"]
            m = re.search(r"Connect to '(.+?)'", s)
            k = (re.findall(r"\b(K\d)\b", s) or [None])[0]
            if m and m.group(1) in names:
                target = m.group(1)
            elif k and k in pair_owner:
                target = pair_owner[k][0]                      # partner side: the board that owns the pair
            else:
                target = None
            two_way = "pair" in s or "Partner of" in s or "side of connection" in s
            plan[(b, c["name"])] = (target, k, two_way)
    return plan


def read_label_plan():
    out = {}
    if LABEL_PLAN.exists():
        for r in csv.DictReader(open(LABEL_PLAN, encoding="utf-8")):
            out[(r["model"], r["column"])] = [x.strip() for x in r["labels"].split(" | ") if x.strip()]
    return out


# ── Monday (read-only) ─────────────────────────────────────────────────────────────────────────────────
def monday(G):
    api = MondayAPI(dry_run=False)
    live = {}
    for b, g in G.items():
        bid = load_model(g["model"]).BOARD.get("board_id")
        if not bid:
            live[b] = None
            continue
        q = (f"query {{ boards(ids: [{int(bid)}]) {{ id name columns {{ id title type description settings }} "
             f"groups {{ id title position }} views {{ id name type }} }} }}")
        d = api.query(q)["boards"]
        live[b] = d[0] if d else {"id": bid, "missing": True}
    return live


# ── checks ─────────────────────────────────────────────────────────────────────────────────────────────
def longest_in_order(mon_order, expect_pos):
    """Largest set of columns already in guide order (longest increasing subsequence); the others were moved."""
    seq = [expect_pos[t] for t in mon_order]
    tails, idx, parent = [], [], [-1] * len(seq)
    import bisect
    for i, x in enumerate(seq):
        k = bisect.bisect_left(tails, x)
        if k == len(tails):
            tails.append(x)
            idx.append(i)
        else:
            tails[k], idx[k] = x, i
        parent[i] = idx[k - 1] if k else -1
    keep, i = set(), idx[-1] if idx else -1
    while i != -1:
        keep.add(mon_order[i])
        i = parent[i]
    return keep


def verify():
    G = guide()
    L = monday(G)
    plan = link_plan(G)
    lplan = read_label_plan()
    by_id = {str(v["id"]): b for b, v in L.items() if v and not v.get("missing")}
    titles = {b: {c["id"]: c["title"].strip() for c in v["columns"]} for b, v in L.items() if v and v.get("columns")}

    findings = defaultdict(list)          # board → [(check, level, text)]
    rows = []                             # one per guide column (+ extras)
    summary = {}

    for b, g in G.items():
        v = L.get(b)
        def add(check, level, text, b=b):
            findings[b].append((check, level, text))
        if not v:
            add("BOARD", "FAIL", "no board_id in model.py — board not built on this account")
            summary[b] = None
            continue
        if v.get("missing"):
            add("BOARD", "FAIL", f"board {v['id']} not found in Monday")
            summary[b] = None
            continue
        if g["kind"] == "board" and v["name"].strip() != b:
            add("BOARD", "FAIL", f"board name in Monday {v['name']!r} ≠ guide {b!r}")

        gcols = g["columns"]
        mcols = [{**c, "title": c["title"].strip(), "settings": c.get("settings") or {}} for c in v["columns"]]
        mby = {}
        for i, c in enumerate(mcols, 1):
            mby.setdefault(c["title"], []).append((i, c))
        mby_lower = {t.lower(): t for t in mby}
        gnames = [c["name"] for c in gcols]

        # COLUMNS: count / extra / duplicate
        if len(gcols) != len(mcols):
            add("COLUMNS", "FAIL", f"guide {len(gcols)} columns, Monday {len(mcols)}")
        for t, lst in mby.items():
            if len(lst) > 1:
                add("COLUMNS", "FAIL", f"duplicate title {t!r} ×{len(lst)} (positions {[i for i, _ in lst]})")
            if t not in gnames:
                i, c = lst[0]
                add("COLUMNS", "FAIL", f"EXTRA column {t!r} (type {c['type']}, id {c['id']}, position {i}) — not in the guide")
                rows.append({"board": b, "guide_no": "", "column": t, "guide_type": "", "how": "",
                             "monday_position": i, "monday_type": c["type"], "column_id": c["id"],
                             "result": "FAIL", "problems": "extra column, not in the guide"})

        # ORDER: Monday order of the guide columns that exist must be 1,2,3… in guide order
        present = [c for c in gcols if c["name"] in mby]
        expect_pos = {c["name"]: i for i, c in enumerate(present, 1)}
        mon_order = [c["title"] for c in mcols if c["title"] in expect_pos]
        actual_pos = {t: i for i, t in enumerate(mon_order, 1)}
        in_place = longest_in_order(mon_order, expect_pos)    # the rest are the columns that were moved

        counts = Counter()
        for c in gcols:
            probs, warns = [], []
            name, gt = c["name"], c["type"]
            entry = mby.get(name)
            if not entry:
                near = mby_lower.get(name.lower())
                probs.append(f"MISSING in Monday" + (f" (Monday has {near!r} — name not exact)" if near else ""))
                add("COLUMNS", "FAIL", f"#{c['n']} {name!r} ({gt}) missing" + (f" — Monday has {near!r}" if near else ""))
                rows.append({"board": b, "guide_no": c["n"], "column": name, "guide_type": gt, "how": c["how"],
                             "monday_position": "", "monday_type": "", "column_id": "", "result": "FAIL",
                             "problems": "; ".join(probs)})
                continue
            pos, m = entry[0]
            s = m["settings"]

            if name not in in_place:
                prev = gcols[gcols.index(c) - 1]["name"] if gcols.index(c) else None
                probs.append(f"ORDER: out of place — Monday place {pos}, guide puts it after {prev!r}")
                add("ORDER", "FAIL", f"#{c['n']} {name!r} is at Monday place {pos}; guide puts it right after "
                                     f"#{c['n'] - 1} {prev!r}")
                counts["order"] += 1
            want = TYPE_MAP.get(gt)
            if want and m["type"] != want:
                probs.append(f"TYPE: guide {gt} → {want}, Monday {m['type']}")
                add("TYPE", "FAIL", f"#{c['n']} {name!r}: guide {gt} ({want}), Monday {m['type']}")

            # LABELS
            if m["type"] in ("status", "dropdown") and gt in ("Status", "Dropdown"):
                glab, extra_ok = guide_labels(gcols, c)
                if m["type"] == "status":
                    ml = [x["label"] for x in sorted(s.get("labels", []), key=lambda x: x.get("index", 0))
                          if x.get("label") and not x.get("is_deactivated")]
                else:
                    ml = [x["label"] for x in s.get("labels", []) if x.get("label") and not x.get("is_deactivated")]
                if glab:
                    miss = [x for x in glab if x not in ml]
                    extra = [x for x in ml if x not in glab]
                    if miss:
                        probs.append(f"LABELS missing: {miss}")
                        add("LABELS", "FAIL", f"#{c['n']} {name!r}: labels missing in Monday: {miss}")
                    if extra:
                        planned = lplan.get((g["model"], name), [])
                        unplanned = [x for x in extra if x not in planned]
                        if not extra_ok or unplanned:
                            probs.append(f"LABELS extra: {unplanned or extra}")
                            add("LABELS", "FAIL" if not extra_ok else "WARN",
                                f"#{c['n']} {name!r}: labels in Monday not in the guide"
                                f"{'' if not extra_ok else ' nor in label_plan.csv'}: {(unplanned or extra)[:15]}"
                                + (f" … (+{len(unplanned or extra) - 15})" if len(unplanned or extra) > 15 else ""))
                        else:
                            warns.append(f"{len(extra)} export labels (allowed, from label_plan.csv)")
                    seq = [x for x in ml if x in glab]
                    if not miss and seq != glab:
                        probs.append("LABELS order differs")
                        add("LABELS", "WARN", f"#{c['n']} {name!r}: label order differs — guide {glab[:8]}… Monday {seq[:8]}…")
                else:
                    warns.append(f"guide gives no fixed list ({c['labels_raw'][:50]!r}); Monday has {len(ml)}")
                if m["type"] == "dropdown":
                    one = "One choice" in c["settings"]
                    several = "Several choices" in c["settings"]
                    lim = bool(s.get("limit_select")) and s.get("label_limit_count") == 1
                    if one and not lim:
                        probs.append("DROPDOWN should allow ONE choice")
                        add("LABELS", "FAIL", f"#{c['n']} {name!r}: guide 'One choice', Monday allows several")
                    if several and lim:
                        probs.append("DROPDOWN should allow several choices")
                        add("LABELS", "FAIL", f"#{c['n']} {name!r}: guide 'Several choices allowed', Monday limits to 1")

            # LINK
            if m["type"] == "board_relation":
                target, k, two_way = plan.get((b, name), (None, None, False))
                ids = [str(x) for x in s.get("boardIds", [])]
                got = [by_id.get(x, f"board {x}") for x in ids]
                if target and got != [target]:
                    probs.append(f"LINK points to {got}, guide {target!r}")
                    add("LINK", "FAIL", f"#{c['n']} {name!r} ({k}): connects to {got}, guide says {target!r}")
                if target and two_way and L.get(target) and titles.get(target):
                    back = [x for x in L[target]["columns"] if x["type"] == "board_relation"
                            and str(v["id"]) in [str(y) for y in (x.get("settings") or {}).get("boardIds", [])]]
                    if not back:
                        probs.append(f"LINK two-way partner missing on {target}")
                        add("LINK", "FAIL", f"#{c['n']} {name!r} ({k}): two-way, but {target!r} has no column linking back")
                if k == "K3" and titles.get(target):
                    back = [x["title"] for x in L[target]["columns"] if x["type"] == "board_relation"
                            and str(v["id"]) in [str(y) for y in (x.get("settings") or {}).get("boardIds", [])]]
                    if back:
                        probs.append(f"LINK K3 is one-way but {target} has {back}")
                        add("LINK", "FAIL", f"#{c['n']} {name!r}: K3 one-way, but {target!r} has a column back: {back}")
                if not probs:
                    warns.append(f"→ {target} ({k}{', two-way' if two_way else ', one-way'})")

            # MIRROR
            if m["type"] == "mirror":
                mt = re.search(r"through '(.+?)' show '(.+?)'", c["settings"])
                rel_ids = list((s.get("relation_column") or {}).keys())
                disp = (s.get("displayed_linked_columns") or [{}])
                disp = disp[0] if isinstance(disp, list) and disp else {}
                if not mt:
                    warns.append("guide gives no 'through … show …'")
                else:
                    through, show = mt.group(1), mt.group(2)
                    rel_titles = [titles[b].get(x, x) for x in rel_ids]
                    if rel_titles != [through]:
                        probs.append(f"MIRROR through {rel_titles}, guide {through!r}")
                        add("MIRROR", "FAIL", f"#{c['n']} {name!r}: mirrors through {rel_titles}, guide {through!r}")
                    tb = by_id.get(str(disp.get("board_id", "")))
                    shown = [titles.get(tb, {}).get(x, x) for x in disp.get("column_ids", [])]
                    exp_tb = plan.get((b, through), (None,))[0]
                    if exp_tb and tb != exp_tb:
                        probs.append(f"MIRROR source board {tb}, guide {exp_tb}")
                        add("MIRROR", "FAIL", f"#{c['n']} {name!r}: source board {tb!r}, guide (via {through!r}) {exp_tb!r}")
                    if shown != [show]:
                        probs.append(f"MIRROR shows {shown}, guide {show!r}")
                        add("MIRROR", "FAIL", f"#{c['n']} {name!r}: shows {shown} of {tb!r}, guide {show!r}")
                    if not probs:
                        warns.append(f"{through} → {tb}.{show}")

            # FORMULA
            if m["type"] == "formula":
                ft = re.search(r"Formula:\s*(.+?)\s*(?:Column description \(exactly\):.*)?$", c["settings"], re.S)
                have = re.sub(r"\{([^{}]+)\}", lambda x: "{" + titles[b].get(x.group(1), x.group(1)) + "}",
                              s.get("formula", "") or "")
                if ft:
                    norm = lambda t: re.sub(r"\s+", " ", t).strip()          # noqa: E731
                    if norm(have) != norm(ft.group(1)):
                        probs.append("FORMULA differs")
                        add("FORMULA", "FAIL", f"#{c['n']} {name!r}: formula differs\n      guide:  {norm(ft.group(1))}\n      Monday: {norm(have)}")

            # DESCRIPTION
            gd, md = (c.get("description") or "").strip(), (m.get("description") or "").strip()
            if gd != md:
                if gd and not md:
                    probs.append("DESCRIPTION missing")
                    add("DESCRIPTION", "FAIL", f"#{c['n']} {name!r}: guide description missing in Monday: {gd[:90]!r}")
                elif md and not gd:
                    probs.append("DESCRIPTION not in guide")
                    add("DESCRIPTION", "WARN", f"#{c['n']} {name!r}: Monday has a description the guide does not give: {md[:90]!r}")
                else:
                    probs.append("DESCRIPTION differs")
                    add("DESCRIPTION", "FAIL", f"#{c['n']} {name!r}: description differs\n      guide:  {gd}\n      Monday: {md}")

            rows.append({"board": b, "guide_no": c["n"], "column": name, "guide_type": gt, "how": c["how"],
                         "monday_position": pos, "monday_type": m["type"], "column_id": m["id"],
                         "result": "FAIL" if probs else "OK", "problems": "; ".join(probs),
                         "note": "; ".join(warns)})

        # GROUPS
        if g["kind"] == "board":
            mg = [x["title"].strip() for x in sorted(v["groups"], key=lambda x: float(x["position"]))]
            for x in mg:
                if x not in g["groups"]:
                    add("GROUPS", "FAIL", f"extra group {x!r} — not in the guide (delete it once it is empty)")
            for x in g["groups"]:
                if x not in mg:
                    add("GROUPS", "FAIL", f"group {x!r} missing")
            if [x for x in mg if x in g["groups"]] != [x for x in g["groups"] if x in mg]:
                add("GROUPS", "FAIL", f"group order differs — guide {g['groups']}, Monday {mg}")
            mv = [x["name"].strip() for x in v.get("views") or []]
            for x in g["views"]:
                if x not in mv:
                    add("VIEWS", "FAIL", f"view {x!r} missing")
            for x in mv:
                if x not in g["views"]:
                    add("VIEWS", "FAIL", f"extra view {x!r} — not in the guide")
            if [x for x in mv if x in g["views"]] != [x for x in g["views"] if x in mv]:
                add("VIEWS", "FAIL", f"view order differs — guide {g['views']}, Monday {mv}")
            summary[b] = {"guide": len(gcols), "monday": len(mcols), "groups": (len(g["groups"]), len(mg)),
                          "views": (len(g["views"]), len(mv))}
        else:
            summary[b] = {"guide": len(gcols), "monday": len(mcols), "groups": None, "views": None}
    return G, L, findings, rows, summary


# ── report ─────────────────────────────────────────────────────────────────────────────────────────────
CHECKS = ["BOARD", "COLUMNS", "ORDER", "TYPE", "LABELS", "LINK", "MIRROR", "FORMULA", "DESCRIPTION", "GROUPS", "VIEWS"]
WHAT_TO_DO = {
    "BOARD": "Rename the board in Monday to the exact guide name (or build it: tools/monday_setup.py build --yes).",
    "COLUMNS": "Create the missing column / delete the extra one (tools/monday_setup.py build --yes creates missing ones).",
    "ORDER": "Drag the column to its guide place in Monday (the API cannot move columns).",
    "TYPE": "Delete and re-create the column with the guide type (type cannot be changed in place for all types).",
    "LABELS": "Add / rename / reorder the labels in the column settings to the guide's exact list.",
    "LINK": "Fix the Connect Boards column so it points to the guide board (tab 5 K1–K6).",
    "MIRROR": "Edit the mirror: choose the guide's link column and the guide's source column.",
    "FORMULA": "Paste the guide formula into the column (tab B, Settings).",
    "DESCRIPTION": "Set the column description to the guide text (tools/monday_setup.py build --yes sets missing ones).",
    "GROUPS": "Create / rename / reorder groups to the guide list; delete leftover default groups once empty.",
    "VIEWS": "Create / rename / reorder the views to the guide list (tools/monday_views.py).",
}


def level_of(fs):
    lv = {x[1] for x in fs}
    return "FAIL" if "FAIL" in lv else "WARN" if "WARN" in lv else "OK"


def write(G, L, findings, rows, summary):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fields = ["board", "guide_no", "column", "guide_type", "how", "monday_position", "monday_type", "column_id",
              "result", "problems", "note"]
    with open(OUT_DIR / "columns.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    total_fail = sum(1 for b in findings for x in findings[b] if x[1] == "FAIL")
    total_warn = sum(1 for b in findings for x in findings[b] if x[1] == "WARN")
    M = [f"# Structure verification — Monday boards vs Developer Migration Guide",
         "",
         f"Generated {now} by `Data_Migration/tests/structure_verification.py` (read-only GraphQL, no changes in Monday).  ",
         f"Source of truth: [{GUIDE_LINK}]({GUIDE_LINK}) — tabs B1 / B1b / B2 / B3 / B4 / B5 (one row = one Monday "
         f"column, left → right), tab 5 links K1–K6, each tab's BOARD SETUP (groups, views).  ",
         f"Account / workspace: the one in `.env` (workspace {config.__dict__.get('WORKSPACE_ID', '') or 'from monday_workspace.json'}), "
         f"boards found through the board ids in each `model.py`.",
         "",
         f"**Result: {'✅ every board matches the guide' if not total_fail else f'❌ {total_fail} problems to fix'}"
         f"{f' · ⚠️ {total_warn} warnings' if total_warn else ''}.**",
         "",
         "## 1. Summary per board",
         "",
         "| Board | Guide columns | Monday columns | " + " | ".join(c.title() for c in CHECKS[1:]) + " | Result |",
         "|---|---|---|" + "---|" * (len(CHECKS) - 1) + "---|"]
    for b in G:
        s, fs = summary.get(b), findings.get(b, [])
        if s is None:
            M.append(f"| {b} | {len(G[b]['columns'])} | — | " + " | ".join("—" for _ in CHECKS[1:]) + " | ❌ not built |")
            continue
        cells = []
        for ch in CHECKS[1:]:
            if ch in ("GROUPS", "VIEWS") and s[ch.lower()] is None:
                cells.append("n/a")
                continue
            sub = [x for x in fs if x[0] == ch]
            n_f = sum(1 for x in sub if x[1] == "FAIL")
            n_w = sum(1 for x in sub if x[1] == "WARN")
            extra = f" ({s[ch.lower()][1]}/{s[ch.lower()][0]})" if ch in ("GROUPS", "VIEWS") else ""
            cells.append(("❌ " + str(n_f) if n_f else "⚠️ " + str(n_w) if n_w else "✅") + extra)
        M.append(f"| {b} | {s['guide']} | {s['monday']} | " + " | ".join(cells) + f" | {ICON[level_of(fs)]} |")

    # how many columns of each HOW / check were verified
    how = Counter((r["board"], r["how"]) for r in rows if r.get("how"))
    M += ["", "What was compared, per column kind (HOW, guide column 4):", "",
          "| HOW | What is checked in Monday | Columns |", "|---|---|---|"]
    desc = {"COPY": "exists · exact name · place · type · description", "MAP": "+ labels exact, same order, one/several choices",
            "MERGE": "+ labels (Status / Dropdown)", "LINK": "Connect Boards → guide board (K1–K6), two-way partner / one-way",
            "MIRROR": "through the guide link, shows the guide column of the linked board",
            "FORMULA": "formula text == guide formula", "CALCULATE": "exists · name · place · type",
            "GENERATE": "exists · name · place · type", "EMPTY": "exists · name · place · type · labels",
            "UPDATES": "exists", "LEGACY NOTE": "exists · name · place · type"}
    for h in sorted({h for _b, h in how}):
        M.append(f"| {h} | {desc.get(h, 'exists · name · place · type')} | {sum(n for (bb, hh), n in how.items() if hh == h)} |")

    # what to fix
    M += ["", "## 2. What to fix", ""]
    if not total_fail and not total_warn:
        M.append("Nothing — every board, column, label, link, mirror, formula, description, group and view matches.")
    for b in G:
        fs = findings.get(b, [])
        if not fs:
            continue
        M += [f"### {b} — {ICON[level_of(fs)]} {sum(1 for x in fs if x[1] == 'FAIL')} problems, "
              f"{sum(1 for x in fs if x[1] == 'WARN')} warnings", ""]
        for ch in CHECKS:
            sub = [x for x in fs if x[0] == ch]
            if not sub:
                continue
            M.append(f"**{ch}** — {WHAT_TO_DO[ch]}")
            M.append("")
            for _c, lv, text in sub[:60]:
                M.append(f"- {ICON[lv]} {text.replace(chr(10), '  ' + chr(10))}")
            if len(sub) > 60:
                M.append(f"- … {len(sub) - 60} more in `Data_Migration/output/structure_check/columns.csv`")
            M.append("")

    # column order per board
    M += ["## 3. Column order — guide # ↔ Monday place, every column", "",
          "Place = position among the board's columns in Monday (1 = item name). ✅ = right place, type, labels, "
          "link / mirror / formula and description; ❌ = see Problems.", ""]
    for b in G:
        br = [r for r in rows if r["board"] == b]
        if not br:
            continue
        ok = sum(1 for r in br if r["result"] == "OK")
        M += [f"<details><summary><b>{b}</b> — {ok}/{len(br)} columns OK</summary>", "",
              "| # | Column (guide) | Type | HOW | Monday place | ✓ | Problems / note |", "|---|---|---|---|---|---|---|"]
        for r in br:
            note = r["problems"] or r.get("note", "")
            M.append(f"| {r['guide_no']} | {r['column']} | {r['guide_type']} | {r['how']} | {r['monday_position']} | "
                     f"{'✅' if r['result'] == 'OK' else '❌'} | {note.replace('|', '/')} |")
        M += ["", "</details>", ""]

    # manual checks
    M += ["## 4. Check by eye in Monday (the API does not return these)", "",
          "| Board | What | Guide says |", "|---|---|---|"]
    for b, g in G.items():
        cols = g["columns"]
        hidden = [c["name"] for c in cols if c["hidden"]]
        locked = [c["name"] for c in cols if c["locked"]]
        if hidden:
            M.append(f"| {b} | Hidden columns ({len(hidden)}) — hidden in every view except 'Legacy Info' | "
                     f"{', '.join(hidden[:12])}{' …' if len(hidden) > 12 else ''} |")
        if locked:
            M.append(f"| {b} | Locked (view-only, edit = board owners) | {', '.join(locked)} |")
        if g["kind"] == "board" and g["views"]:
            M.append(f"| {b} | View filters / sorts / shown columns (column 10 'View(s)') | "
                     f"{len(g['views'])} views: {' · '.join(g['views'])} |")
    M += ["", f"Per-column CSV: `Data_Migration/output/structure_check/columns.csv` ({len(rows)} rows).", ""]
    OUT_MD.write_text("\n".join(M), encoding="utf-8")
    return total_fail, total_warn


def main():
    strict = "--strict" in sys.argv                     # exit 1 when a problem is found (CI / before a load)
    G, L, findings, rows, summary = verify()
    fails, warns = write(G, L, findings, rows, summary)
    for b in G:
        fs = findings.get(b, [])
        print(f"{ICON[level_of(fs)]} {b:<28} {sum(1 for x in fs if x[1] == 'FAIL'):>3} problems  "
              f"{sum(1 for x in fs if x[1] == 'WARN'):>3} warnings")
    print(f"→ {OUT_MD}\n→ {OUT_DIR / 'columns.csv'}")
    return 1 if fails and strict else 0


if __name__ == "__main__":
    sys.exit(main())
