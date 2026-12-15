"""MIGRATED ITEMS report — the NEW items (test-case load) and their status, then the other items still on the boards.

    python Data_Migration/tools/migrated_items_report.py   → MIGRATED_ITEMS.md in the project root

Sources:
  output/test_cases_items.csv   — written by tools/test_cases.py: one row per Monday item of each test record, with the
                                  read-back match (verify_load: columns matching / differences)
  output/test_cases_results.csv — the case checks (PASS / FAIL) of the same run
  output/item_map.csv + crosswalk.csv — every loaded item (written by migrate.py)
  Monday read-back             — item name, group, number of Updates; an item that is gone is flagged.
Refresh the status first with `tools/test_cases.py --check-only` (read-only) or `--yes` (delete + reload).
"""
import csv
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import config                                                       # noqa: E402
from core.monday_api import MondayAPI                               # noqa: E402
from core.families import build_families                            # noqa: E402
from core.readers import read_all                                   # noqa: E402

OUT = config.PROJECT_DIR / "MIGRATED_ITEMS.md"
ITEM_MAP = config.OUTPUT_DIR / "item_map.csv"
TC_ITEMS = config.OUTPUT_DIR / "test_cases_items.csv"
TC_RESULTS = config.OUTPUT_DIR / "test_cases_results.csv"
SCHEMA_FLAGS = config.OUTPUT_DIR / "schema_check" / "flagged_cells.csv"   # tools/schema_check.py
BOARD_ORDER = ["Leads Pipeline", "Leads Pipeline — Subitems", "Student Database", "Family Database", "Test Scores",
               "College Planning"]


def rows(p):
    return list(csv.DictReader(open(p, encoding="utf-8-sig"))) if p.exists() else []


def cell(x):
    return str(x).replace("|", "/").replace("\n", " ")


def main():
    imap, cw = rows(ITEM_MAP), rows(config.CROSSWALK_CSV)
    if not imap:
        raise SystemExit("output/item_map.csv is empty — nothing loaded yet.")
    tc_items, tc_res = rows(TC_ITEMS), rows(TC_RESULTS)
    api = MondayAPI(dry_run=False)
    slug = api.query("query { account { slug } }")["account"]["slug"]

    item = {}                    # (board, file, ontraport id) → monday item id
    for r in imap:
        if r["board"] not in ("UPDATES", "LINKS"):
            item[(r["board"], r["file"], r["ontraport_id"])] = r["item_id"]
    xw = {(r["file"], r["ontraport_id"]): r for r in cw}
    by_item = {i: k for k, i in item.items()}

    ids_ = sorted(set(item.values()) | {r["item_id"] for r in tc_items}, key=int)
    info = {}
    for i in range(0, len(ids_), 25):
        q = (f"query {{ items(ids: [{','.join(ids_[i:i + 25])}]) {{ id name state board {{ id }} group {{ title }} "
             "updates(limit: 100) { id } } }")
        for it in api.query(q)["items"]:
            info[it["id"]] = it

    data = read_all()
    fams = build_families(data)                                   # C7: same family matching as the loader
    pipes_of = {cid: f.pipelines for cid, f in fams.families.items()}

    def link(iid):
        if not iid:
            return "—"
        it = info.get(str(iid))
        if not it:
            return f"{iid} ⚠ not in Monday"
        return f"[{iid}](https://{slug}.monday.com/boards/{it['board']['id']}/pulses/{iid})"

    def group(iid):
        return (info.get(str(iid)) or {}).get("group", {}).get("title", "")

    def upd(iid):
        it = info.get(str(iid))
        return len(it["updates"]) if it else 0

    def status(r):
        if str(r["item_id"]) not in info:
            return "❌ not in Monday"
        m, n = int(r["columns_matching"] or 0), int(r["columns_with_value"] or 0)
        if r["differences"] not in ("", "—"):
            return f"⚠ {r['differences']}"
        return f"✅ loaded · matched ({m} columns checked, {n} with a value)"

    # ---------- case checks per case ----------
    res_by_case = defaultdict(list)
    for r in tc_res:
        res_by_case[r["case"]].append(r)
    checked_at = tc_res[0]["checked_at"].replace("T", " ") if tc_res else "—"
    n_pass = sum(r["result"] == "PASS" for r in tc_res)
    n_fail = len(tc_res) - n_pass

    recs = []                                    # records in case order
    for r in tc_items:
        if r["record"] not in [x[0] for x in recs]:
            recs.append((r["record"], r["case"], r["case_title"]))
    new_ids = {r["item_id"] for r in tc_items}
    new_ok = {r["item_id"] for r in tc_items if status(r).startswith("✅")}          # unique items (case 3 + 8 share a family)
    prev_ids = set(item.values()) - new_ids
    new_leads = {r["item_id"] for r in tc_items if r["board"] == "Leads Pipeline"}

    # ---------- errors per item: migration_log rows of the item's own load + schema check ----------
    PRIMARY = {"Contacts": "Leads Pipeline", "Students": "Leads Pipeline — Subitems", "Pipelines": "Leads Pipeline"}
    log = rows(config.MIGRATION_LOG_CSV)
    loaded_at = {(r["file"], r["ontraport_id"]): r["loaded_at"] for r in cw if r.get("loaded_at")}
    errs = defaultdict(dict)                    # item id → {(issue, field, value): detail}
    by_rec = defaultdict(list)                  # (log file, ontraport id) → log rows
    for r in log:
        if r["issue_type"] not in ("EXCLUDED",):
            by_rec[(r["file"], r["ontraport_id"])].append(r)
    for iid, (b, f, o) in by_item.items():
        t = loaded_at.get((f, o)) or loaded_at.get(("Contacts", o)) or ""
        if not t:
            continue
        lo = (datetime.fromisoformat(t) - timedelta(hours=3)).isoformat(timespec="seconds")
        cand = by_rec.get((b, o), []) + (by_rec.get((f, o), []) if PRIMARY.get(f) == b else [])
        for r in cand:
            if lo <= r["timestamp"] <= t:                                   # this item's own (latest) load only
                errs[iid][(r["issue_type"], r["field"], r["value"])] = r["detail"]
    flag = defaultdict(list)                    # item id → schema-check rows
    for r in rows(SCHEMA_FLAGS):
        for part in r["in_monday"].split("; "):
            if part and part != "not loaded yet":
                flag[part.rsplit(" ", 1)[-1]].append(r)

    def err_text(iid):
        c = Counter(k[0] for k in errs.get(iid, {}))
        sf = flag.get(iid, [])
        out = [f"{k} {n}" for k, n in sorted(c.items())]
        if sf:
            out.append(f"**COLUMN_MISMATCH {len(sf)}**")
        return " · ".join(out) or "none"

    def todo(iid):
        e, sf = errs.get(iid, {}), flag.get(iid, [])
        t = []
        if sf:
            t.append("shifted columns: " + ", ".join(f"{r['column']} holds a {r['belongs_to']}" for r in sf)
                     + " → fix in Monday later (correct value is in the Legacy Note)")
        if any(k[0] == "UNKNOWN_VALUE" for k in e) and not sf:
            t.append("value not a label → in Legacy Note; Bilal decides the label")
        if any(k[0] == "INVALID_FORMAT" for k in e):
            t.append("bad format (" + ", ".join(sorted({k[1] for k in e if k[0] == 'INVALID_FORMAT'})) +
                     ") → in Legacy Note; correct in Monday if needed")
        if any(k[0] == "CONFLICT" for k in e):
            t.append("Contacts and Pipelines/Students disagree → Contacts value kept; check")
        if any(k[0] == "STAGE_FALLBACK" for k in e):
            t.append("Student Stage by fallback rule → check")
        if any(k[0] == "NO_FAMILY_MATCH" for k in e):
            t.append("no family found → Needs Review; match it to a family")
        if any(k[0] == "API_ERROR" for k in e):
            t.append("**Monday refused a value → reload**")
        return "; ".join(t) or "nothing"

    L = [f"# Migrated items — Ontraport → Monday ({config.ENVIRONMENT})", "",
         f"Generated {datetime.now():%m/%d/%Y %H:%M} by `Data_Migration/tools/migrated_items_report.py`. "
         "Item IDs link to the item in Monday. Run logs: [MIGRATED_ITEMS_LOGS.md](MIGRATED_ITEMS_LOGS.md).", ""]

    # ---------- status at a glance ----------
    L += ["## Status", "",
          "This file has two separate parts:", "",
          "- **PART A — NEW items:** the 16 data-mismatch / rule-breaking cases from Bilal's list "
          "(`TC_McLean_TEST_Records_for_Developer.xlsx`, 10 Dec 2026) — the items you asked to migrate.",
          "- **PART B — PREVIOUS items:** the earlier test loads (09–10 Dec: 10-family test + rule-coverage sample). "
          "Not part of the 16 cases.", "",
          f"- **NEW:** {len(recs)} test records → {len(new_ids)} Monday items · "
          f"**{len(new_ok)} / {len(new_ids)} loaded and matched** column by column "
          f"(each record loaded and read back on its own).",
          f"- **Case checks:** **{n_pass} PASS · {n_fail} FAIL** (last checked {checked_at}). "
          "Cases 15–16 are checked offline — their record (900124) is only in "
          "`TC_McLean_TEST_Records_for_Developer.xlsx`.",
          f"- **PREVIOUS:** {len(prev_ids)} items from the earlier loads (Part B). "
          "All test items (new and previous) are deleted before the real migration (`migrate.py --reset --yes`).",
          "- Cases 3 and 8 are the same family (Mike Kane, Contact 3807): its 2 items are counted once.", ""]
    boards = Counter(b for (b, _f, _o) in item)
    newb = Counter(b for b, i in {(r["board"], r["item_id"]) for r in tc_items})
    L += ["| Board | NEW (16 cases) | PREVIOUS loads | All items on the board |", "|---|---|---|---|"]
    L += [f"| {b} | {newb.get(b, 0)} | {boards.get(b, 0) - newb.get(b, 0)} | {boards.get(b, 0)} |" for b in BOARD_ORDER]
    L += [f"| **Total** | **{len(new_ids)}** | **{len(prev_ids)}** | **{sum(boards.values())}** |", ""]

    def tally(ids):
        c = Counter(k[0] for i in ids for k in errs.get(i, {}))
        c["COLUMN_MISMATCH (schema check)"] = sum(len(flag.get(i, [])) for i in ids)
        return c, sum(1 for i in ids if errs.get(i) or flag.get(i))
    cn, nn = tally(new_ids)
    cp, np_ = tally(prev_ids)
    sf_all = rows(SCHEMA_FLAGS)
    L += ["## Errors and what to do", "",
          "Errors = rows of `output/migration_log.csv` written by each item's own load, plus the column-schema check "
          "(`tools/schema_check.py`, schema files in `.claude/schema/`). No item was skipped: every bad value is blank "
          "in its column, kept in the item's Legacy Note and logged (rules C12 / C25).", "",
          "| Error type | NEW items | PREVIOUS items | Meaning | What to do |", "|---|---|---|---|---|"]
    MEAN = {"UNKNOWN_VALUE": ("value is not a label of the Monday column", "Bilal decides: map to a label or leave it in the Legacy Note"),
            "INVALID_FORMAT": ("phone / email / date / name that is not valid", "correct the record in Monday later if needed"),
            "CONFLICT": ("two exports disagree", "Contacts value kept (C7) — check if wrong"),
            "STAGE_FALLBACK": ("Student Stage set by a fallback row (C23 rows 12–14)", "check the stage"),
            "NOTES_NOT_SPLIT": ("old notes could not be split into dated Updates", "none — full text posted as one Update"),
            "NOT_A_USER": ("person is not a Monday user", "People pass"),
            "NO_FAMILY_MATCH": ("record with no family (C19) → own item in group Needs Review", "Bilal / Michelle match it to a family"),
            "NO_STUDENT_DB": ("test score / college record of a student who never enrolled → no Student DB link",
                              "none (guide rule); check if the student should be enrolled"),
            "API_ERROR": ("Monday refused a value", "fix and reload the item"),
            "COLUMN_MISMATCH (schema check)": ("a cell holds another column's value (shifted columns)",
                                               "correct School / Grade / District in Monday later — see Part C")}
    for k in sorted(set(cn) | set(cp)):
        if cn[k] or cp[k]:
            m = MEAN.get(k, ("", ""))
            L.append(f"| {k} | {cn[k]} | {cp[k]} | {m[0]} | {m[1]} |")
    L += [f"| **Items with at least one error** | **{nn} / {len(new_ids)}** | **{np_} / {len(prev_ids)}** | | |", "",
          f"Column schema check over ALL records: **{len(sf_all)} cells in "
          f"{len({(r['file'], r['ontraport_id']) for r in sf_all})} records** hold another column's value; "
          f"{len({(r['file'], r['ontraport_id']) for r in sf_all if r['load']})} of those records are already in Monday "
          "(Part C).", ""]

    # ---------- new items: one line per case ----------
    def case_item(rec, its):                    # the item named in the case list (student / contact / pipeline)
        f, oid = rec.split(":")
        want = {"Students": "Leads Pipeline — Subitems", "Contacts": "Leads Pipeline"}.get(f, "Leads Pipeline")
        r = next((r for r in its if r["board"] == want and (f == "Pipelines" or r["ontraport_id"] == oid)), None)
        return (info.get(r["item_id"]) or {}).get("name", "") if r else ""

    L += ["---", "", "# PART A — NEW items: Bilal's 16 test cases (10 Dec 2026)", "",
          "## A1. Summary per case", "",
          "| Case | Item (case list) | Ontraport record | What it tests | Family (Leads item) | Monday items | "
          "Load + match | Case checks |", "|---|---|---|---|---|---|---|---|"]
    for rec, case, title in recs:
        its = [r for r in tc_items if r["record"] == rec]
        lead = next((r["item_id"] for r in its if r["board"] == "Leads Pipeline"), "")
        ok_items = sum(status(r).startswith("✅") for r in its)
        cr = res_by_case.get(case, [])
        cp = sum(r["result"] == "PASS" for r in cr)
        L.append(f"| {case} | {cell(case_item(rec, its))} | {rec} | {cell(title)} | "
                 f"{cell((info.get(lead) or {}).get('name', ''))} {link(lead)} | "
                 f"{len(its)} | {'✅' if ok_items == len(its) else '⚠'} {ok_items}/{len(its)} | "
                 f"{'✅' if cp == len(cr) else '❌'} {cp}/{len(cr)} PASS |")
    for case in ("15", "16", "all"):
        cr = res_by_case.get(case, [])
        if cr:
            cp = sum(r["result"] == "PASS" for r in cr)
            what = {"15": "Broken characters / hidden spaces / phone with extension (offline)",
                    "16": "Impossible date / short school name (offline)",
                    "all": "No new labels · every logged value in a Legacy Note · no API_ERROR"}[case]
            who = {"15": "Case S19 Text repair", "16": "S19a Case"}.get(case, "all records")
            rec_ = {"15": "Contact 900124", "16": "Student 900124"}.get(case, "—")
            L.append(f"| {case} | {who} | {rec_} | {what} | not loaded (row only in the xlsx) | — | — | "
                     f"{'✅' if cp == len(cr) else '❌'} {cp}/{len(cr)} PASS |" if case != "all" else
                     f"| all | {who} | — | {what} | — | — | — | {'✅' if cp == len(cr) else '❌'} {cp}/{len(cr)} PASS |")
    L.append("")

    def id_list(ids, case_of=None):              # every Monday item: board, Ontraport record, item link, name
        out = ["| # | Board | Ontraport record | Monday item | Name | Group |" + (" Case |" if case_of else "")
               + " Errors logged | What to do |", "|---|---|---|---|---|---|" + ("---|" if case_of else "") + "---|---|"]
        srt = sorted(ids, key=lambda i: (BOARD_ORDER.index(by_item[i][0]) if i in by_item and by_item[i][0]
                                         in BOARD_ORDER else 9, int(i)))
        for n, i in enumerate(srt, 1):
            k = by_item.get(i, ("", "", ""))
            out.append(f"| {n} | {k[0]} | {k[1]} {k[2]} | {link(i)} | {cell((info.get(i) or {}).get('name', ''))} | "
                       f"{group(i)} |" + (f" {case_of.get(i, '')} |" if case_of else "")
                       + f" {err_text(i)} | {cell(todo(i))} |")
        return out + [""]

    # ---------- new items: every item ID, then detail per case ----------
    case_of = defaultdict(set)
    for r in tc_items:
        case_of[r["item_id"]].add(int(r["case"]))
    L += [f"## A2. All NEW Monday item IDs ({len(new_ids)})", ""]
    L += id_list(new_ids, {i: ", ".join(map(str, sorted(c))) for i, c in case_of.items()})
    L += ["## A3. Detail per case — every Monday item and its status", ""]
    for rec, case, title in recs:
        its = sorted((r for r in tc_items if r["record"] == rec),
                     key=lambda r: (BOARD_ORDER.index(r["board"]) if r["board"] in BOARD_ORDER else 9, int(r["item_id"])))
        L += [f"### Case {case} — {case_item(rec, [r for r in tc_items if r['record'] == rec])} · {title}", "",
              f"Test record: **{rec}**", "",
              "| Board | Ontraport ID | Account / Student ID | Monday item | Name | Group | Updates | Status | "
              "Errors logged | What to do |", "|---|---|---|---|---|---|---|---|---|---|"]
        for r in its:
            k = by_item.get(r["item_id"])
            x = xw.get((k[1], k[2]), {}) if k else {}
            cid = x.get("student_id") if r["board"] in ("Student Database",) else x.get("account_id", "")
            L.append(f"| {r['board']} | {r['ontraport_id']} | {cid or ''} | {link(r['item_id'])} | "
                     f"{cell((info.get(r['item_id']) or {}).get('name', ''))} | {group(r['item_id'])} | "
                     f"{upd(r['item_id'])} | {cell(status(r))} | {err_text(r['item_id'])} | {cell(todo(r['item_id']))} |")
        cr = res_by_case.get(case, [])
        if cr:
            L += ["", "| Case check | Result | What Monday shows |", "|---|---|---|"]
            for c in cr:
                L.append(f"| {cell(c['check'])} | {'✅ PASS' if c['result'] == 'PASS' else '❌ FAIL'} | "
                         f"{cell(c['detail'])[:140]} |")
        L.append("")
    for case in ("15", "16", "all"):
        cr = res_by_case.get(case, [])
        if cr:
            L += [f"### Case {case}" + (" — offline checks (no Monday item)" if case != "all" else " — whole run"), "",
                  "| Check | Result | Detail |", "|---|---|---|"]
            L += [f"| {cell(c['check'])} | {'✅ PASS' if c['result'] == 'PASS' else '❌ FAIL'} | {cell(c['detail'])[:140]} |"
                  for c in cr]
            L.append("")

    # ---------- the other items still on the boards ----------
    leads = sorted(((f, o, i) for (b, f, o), i in item.items() if b == "Leads Pipeline" and i not in new_leads),
                   key=lambda x: int(x[2]))
    pb = Counter(b for (b, _f, _o), i in item.items() if i in prev_ids)
    L += ["---", "", "# PART B — PREVIOUS items (earlier test loads, not the 16 cases)", "",
          "Loaded on 09–10 Dec by the 10-family test and the rule-coverage sample (`migrate.py --first 10` / "
          "`--sample`); last full check: 25,631 columns compared, 0 differences after the fixes. One row per family.", "",
          "## B1. Previous families (one row per family)", "",
          "Items per board: " + " · ".join(f"{b} {pb.get(b, 0)}" for b in BOARD_ORDER) + f" · **total {len(prev_ids)}**", "",
          "| # | Family (Leads item) | Contact ID | Account ID | Leads item | Group | Pipelines | Students | "
          "Family DB item | Status |", "|---|---|---|---|---|---|---|---|---|---|"]
    for n, (f, oid, iid) in enumerate(leads, 1):
        it = info.get(iid, {})
        pids = [p["ID"] for p in pipes_of.get(oid, [])] if f == "Contacts" else [oid]
        sids = [o for (b, ff, o) in item if b == "Leads Pipeline — Subitems"
                and xw.get(("Students", o), {}).get("monday_parent_item_id") == iid]
        fd = item.get(("Family Database", "Contacts", oid))
        st = "✅ in Monday" if it else "❌ not in Monday"
        L.append(f"| {n} | {cell(it.get('name', ''))} | {oid if f == 'Contacts' else f'({f} {oid})'} | "
                 f"{xw.get((f, oid), {}).get('account_id', '')} | {link(iid)} | {group(iid)} | "
                 f"{', '.join(map(str, pids)) or '—'} | {', '.join(sorted(sids, key=int)) or '—'} | "
                 f"{link(fd) if fd else '—'} | {st} |")
    L.append("")
    L += [f"## B2. All PREVIOUS Monday item IDs ({len(prev_ids)})", ""]
    L += id_list(prev_ids)

    # ---------- Part C: column mismatches (schema check) ----------
    L += ["---", "", "# PART C — Data mismatch: cells that hold another column's value", "",
          "From `tools/schema_check.py` against the schema files in `.claude/schema/` (what each column may hold). "
          "At load these values are NOT put in the wrong Monday column: the column stays blank, the value goes to the "
          "Legacy Note and is logged UNKNOWN_VALUE with 'COLUMN_MISMATCH: value belongs to …'. "
          "Later the listed Monday items get the right values (development / testing phase: not changed yet).", "",
          "| Record | Name | Column | Value in it | It is a | In Monday | Load |", "|---|---|---|---|---|---|---|"]
    for r in sorted(sf_all, key=lambda r: (r["load"] == "", r["load"], r["file"], int(r["ontraport_id"] or 0))):
        ims = " ".join(link(p_.rsplit(" ", 1)[-1]) for p_ in r["in_monday"].split("; ") if p_ != "not loaded yet")               or "not loaded yet"
        L.append(f"| {r['file']} {r['ontraport_id']} | {cell(r['record'])} | {r['column']} | {cell(r['value'])} | "
                 f"{r['belongs_to'] or r['problem']} | {ims} | {r['load'] or '—'} |")
    L.append("")

    OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"→ {OUT}  ({len(new_ids)} new items of {len(recs)} test records, {sum(boards.values())} items in all)")


if __name__ == "__main__":
    main()
