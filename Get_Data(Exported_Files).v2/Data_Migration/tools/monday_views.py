"""SAVED VIEWS (guide Step 4, B-tab 'VIEWS' + column 10 'View(s)') — created in Monday via create_view_table.

    python Data_Migration/tools/monday_views.py              # preview every view (no API writes)
    python Data_Migration/tools/monday_views.py --yes        # create the missing views, write view IDs into model.py
    python Data_Migration/tools/monday_views.py --yes --recreate   # delete our views and create them again

Per board, in the guide's order, all as Table views. In each view: show ONLY the item name (+ on Leads the subitems)
and the columns whose column 10 'View(s)' names that view (or 'All views'); every other column is hidden; board
order. Leads subitem columns: shown in the Leads views their column 10 names, hidden in the others.
Filters / sorts: exactly the B-tab VIEWS text (quoted next to each one below). Board groups stay as they are.

Not possible through the API (do by hand, guide Step 4): renaming the board's 'Main Table' to the default view's
name, hiding columns on the Main Table itself, column permissions ('Lock (view-only)').
The default view is therefore ALSO created as a saved view with its exact name, filter, sort and columns.
The token is read by config.py from .env at runtime — this script never prints it.
"""
import argparse
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import config                                                       # noqa: E402
from core.monday_api import MondayAPI, MondayAPIError, gql_str      # noqa: E402
from tools.build_models import update_ids                           # noqa: E402
from tools.monday_ids import assert_profile                         # noqa: E402
from tools.monday_setup import load_model                           # noqa: E402

LEADS, SUB, SD, FD, TS, CP = ("Leads_Pipeline/model.py", "Leads_Pipeline/model_subitems.py",
                              "Student_Database/model.py", "Family_Database/model.py",
                              "Test_Scores/model.py", "College_Planning/model.py")
BOARDS = (LEADS, SD, FD, TS, CP)            # the subitems board has no views of its own (B1b setup)

# Filters / sorts per view, transcribed from the B-tab VIEWS text. ('status', column, [labels], 'any_of'|'not_any_of')
# ('dropdown', column, [labels], 'any_of') · ('date_today', column, 'lower_than_or_equal')
NOT_PARTNER = ("status", "Stage", ["Partner"], "not_any_of")
SPEC = {
    LEADS: {
        "Active Pipeline": {"filter": [NOT_PARTNER], "sort": [("Aged Date", "desc")]},        # B1 view 1
        "Follow-ups Due": {"filter": [("date_today", "Next Touch Date", "lower_than_or_equal"), NOT_PARTNER],
                           "sort": [("Next Touch Date", "asc")]},                             # B1 view 2 (rev 9 name)
        "Evaluations without Results Meeting": {                                              # B1 view 3
            "filter": [("status", "Stage", ["Evaluation Completed – Results Meeting Not Yet Scheduled"], "any_of")],
            "sort": [("Evaluation Date(s)", "asc")]},
        "Emergency Info": {},                                                                 # B1 view 4: no filter
        "Sales Details": {"filter": [NOT_PARTNER]},                                           # B1 view 5
        "Web Inquiries": {"filter": [NOT_PARTNER]},                                           # B1 view 6
        "Source Review": {"filter": [("dropdown", "Source - How did you first hear about us?",  # B1 view 7 (OR)
                                      ["Previous Client / Sibling of Current Student",
                                       "Sibling of Current / Past Student"], "any_of")]},
        "Needs Review": {"filter": [("status", "Stage", ["Needs Review"], "any_of")]},         # B1 view 8
        "Partners": {"filter": [("status", "Stage", ["Partner"], "any_of")]},                  # B1 view 9
        "Legacy Info": {},                                                                    # B1 view 10
    },
    SD: {
        "All Students": {},                                                                   # B2 view 1
        "Active Students": {"filter": [("status", "Status", ["Active"], "any_of")]},           # B2 view 2
        "Watchlist": {"filter": [("status", "Watchlist", ["Yes"], "any_of")]},                # B2 view 3
        "Health & Learning": {}, "Evaluations": {}, "Enrollment History": {},                 # B2 views 4–6
        "Test Prep": {}, "College Planning": {}, "Legacy Info": {},                           # B2 views 7–9
    },
    FD: {
        "All Families": {},                                                                   # B3 view 1
        "Active Families": {"filter": [("status", "Family Status", ["Active"], "any_of")]},   # B3 view 2
        "Inactive Families": {"filter": [("status", "Family Status", ["Inactive"], "any_of")]},  # B3 view 3
        "Acknowledgements": {"sort": [("Acknowledgements Status", "asc")]},                   # B3 view 4
        "Emergency Info": {}, "Legacy Info": {},                                              # B3 views 5–6
    },
    TS: {"All Tests": {}, "SAT": {}, "ACT": {}, "PSAT": {}},                                  # B4 views 1–4
    CP: {"All": {}, "Colleges Applied To": {}, "College Offers": {},                         # B5 views 1–3
         "College Offer Accepted": {"filter": [("not_empty", "College Offer Accepted")],      # B5 view 4
                                    "sort": [("Year Starting College", "desc")]},
         "Scholarship Offers": {}},                                                           # B5 view 5
}


def live_columns(api, board_id):
    cols = api.query(f"query {{ boards(ids: [{int(board_id)}]) {{ columns {{ id title type settings_str }} }} }}")
    return {c["id"]: c for c in cols["boards"][0]["columns"]}


def label_ids(col, labels):
    s = json.loads(col.get("settings_str") or "{}")
    raw = s.get("labels")
    if isinstance(raw, dict):                                        # status: {"index": "Label"}
        by = {v.lower(): int(k) for k, v in raw.items() if v}
    else:                                                            # dropdown: [{"id", "name"}]
        by = {x["name"].lower(): int(x["id"]) for x in raw or []}
    missing = [x for x in labels if x.lower() not in by]
    if missing:
        raise SystemExit(f"Label(s) {missing} not on column {col['title']!r} — the view filter can't be built")
    return [by[x.lower()] for x in labels]


def visible(c, view, all_names):
    vs = c["views"] if isinstance(c["views"], list) else [c["views"]]
    return "All views" in vs or view in vs


def view_payload(m, sub, view, live):
    """create_view_table arguments for one view of model m."""
    cols = {c["name"]: c for c in m.COLUMNS}
    names = [v["name"] for v in m.BOARD["views"]]
    props, order = [], []
    for c in m.COLUMNS:
        cid = c["column_id"]
        if c["monday_type"] is None:                                     # 'Updates (historical notes)': panel, not a column
            continue
        if not cid:
            raise SystemExit(f"{m.BOARD['name']}: column {c['name']!r} has no column_id — run monday_setup.py sync")
        order.append(cid)
        if c["monday_type"] == "name":
            props.append({"column_id": cid, "visible": True})             # item name: every view
        else:
            props.append({"column_id": cid, "visible": visible(c, view, names)})
    settings = {"columns": {"column_properties": props, "column_order": order}}
    if sub is not None:                                                  # Leads: subitem columns per column 10
        settings["columns"]["subitems_column_properties"] = [
            {"column_id": c["column_id"], "visible": c["monday_type"] == "name" or visible(c, view, names)}
            for c in sub.COLUMNS if c["column_id"]]
    spec = SPEC[m.__rel__][view]
    rules = []
    for f in spec.get("filter", []):
        col = cols[f[1]]
        if f[0] in ("status", "dropdown"):
            rules.append({"column_id": col["column_id"], "compare_value": label_ids(live[col["column_id"]], f[2]),
                          "operator": f[3]})
        elif f[0] == "not_empty":
            rules.append({"column_id": col["column_id"], "compare_value": [], "operator": "is_not_empty"})
        elif f[0] == "date_today":
            rules.append({"column_id": col["column_id"], "compare_value": ["TODAY"], "operator": f[2]})
    filt = {"rules": rules, "operator": "and"} if rules else None
    sort = [{"column_id": cols[n]["column_id"], "direction": d} for n, d in spec.get("sort", [])] or None
    return settings, filt, sort


def gql_input(v):
    """Python → GraphQL input literal (enum values for operator/direction are unquoted)."""
    if isinstance(v, dict):
        parts = []
        for k, x in v.items():
            if k in ("operator", "direction") and isinstance(x, str):
                parts.append(f"{k}: {x}")
            else:
                parts.append(f"{k}: {gql_input(x)}")
        return "{" + ", ".join(parts) + "}"
    if isinstance(v, list):
        return "[" + ", ".join(gql_input(x) for x in v) + "]"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    return gql_str(v)


def mutation(board_id, name, settings, filt, sort):
    args = [f"board_id: {int(board_id)}", f"name: {gql_str(name)}", f"settings: {gql_input(settings)}"]
    if filt:
        args.append(f"filter: {gql_input(filt)}")
    if sort:
        args.append(f"sort: {gql_input(sort)}")
    return "mutation { create_view_table(" + ", ".join(args) + ") { id name } }"


def existing_views(api, board_id):
    d = api.query(f"query {{ boards(ids: [{int(board_id)}]) {{ views {{ id name type }} }} }}")
    return {v["name"]: v["id"] for v in d["boards"][0]["views"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--yes", action="store_true")
    ap.add_argument("--recreate", action="store_true", help="delete the guide's views first, then create them")
    a = ap.parse_args()
    api = MondayAPI(dry_run=False)
    ws = config.workspace_id()
    if not ws:
        saved = config.MIGRATION_DIR / "monday_workspace.json"
        ws = json.loads(saved.read_text(encoding="utf-8")).get(config.ENVIRONMENT) if saved.exists() else None
    assert_profile(api, ws)                                          # never write with another account's IDs
    sub = load_model(SUB)
    total = 0
    for rel in BOARDS:
        m = load_model(rel)
        m.__rel__ = rel
        bid = m.BOARD["board_id"]
        live = live_columns(api, bid)
        have = existing_views(api, bid)
        ids = {}
        print(f"\n{m.BOARD['name']} ({bid}) — {len(m.BOARD['views'])} views")
        for v in sorted(m.BOARD["views"], key=lambda x: x["order"]):
            name = v["name"]
            settings, filt, sort = view_payload(m, sub if rel == LEADS else None, name, live)
            shown = sum(1 for p in settings["columns"]["column_properties"] if p["visible"])
            desc = (f"  {v['order']:>2}. {name:<38} columns {shown:>3}"
                    + (f" · filter {json.dumps(filt['rules'], ensure_ascii=False)}" if filt else " · no filter")
                    + (f" · sort {sort}" if sort else "") + (" · DEFAULT" if v["default"] else ""))
            if name in have and a.recreate and a.yes:
                api.query(f"mutation {{ delete_view(board_id: {int(bid)}, view_id: {int(have.pop(name))}) {{ id }} }}")
            if name in have:
                ids[name] = have[name]
                print(desc + f" · exists ({have[name]})")
                continue
            if not a.yes:
                print(desc + " · would create")
                continue
            try:
                r = api.query(mutation(bid, name, settings, filt, sort))["create_view_table"]
                ids[name] = r["id"]
                total += 1
                print(desc + f" · CREATED {r['id']}")
            except MondayAPIError as e:
                print(desc + f" · ERROR {str(e)[:400]}")
        if ids and a.yes:
            update_ids(rel, views=ids)
    print(f"\n{total} view(s) created." if a.yes else "\nPreview only — run with --yes to create.")
    print(f"(Relative date filter 'today' = Monday's TODAY, evaluated each time the view opens; today is {date.today()}.)")


if __name__ == "__main__":
    main()
