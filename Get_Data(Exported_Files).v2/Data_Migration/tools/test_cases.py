"""TEST CASES — data mismatch / rule-breaking records (Bilal's list, 10 Dec 2026): load them and check each outcome.

    MIGRATION_INPUT_STAGE=4 python Data_Migration/tools/test_cases.py --yes

1. counts the live labels of School / Grade Level / School District / State / Source (no new label may appear),
2. deletes ONLY these families' old TEST items (migrate.py --reset --records) and loads them again (--records),
3. reads every item back from Monday and checks the expected result of each case,
4. counts the labels again, and checks that every issue logged for these records has its value in a Legacy Note.
Results → MIGRATED_ITEMS_LOGS.md (project root) via core/runlog.py. Cases 15/16 (special row 900124) are only in
TC_McLean_TEST_Records_for_Developer.xlsx: their rules are checked offline on the exact values from the case list.
"""
import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import config                                                       # noqa: E402
from core import option_lists, rules, runlog                        # noqa: E402
from core.monday_api import MondayAPI                               # noqa: E402
from tools.migrate import ITEM_MAP, LEADS, SD, SUB, TS, RELS        # noqa: E402
from tools.monday_setup import load_model                           # noqa: E402

RECORDS = ("Students:2049,Students:2068,Students:2048,Students:2069,Students:2061,Students:2062,Contacts:24,"
           "Contacts:3807,Contacts:6142,Contacts:1844,Contacts:5610,Students:1715,Students:2607,Pipelines:674")
LABEL_COLS = {LEADS: ["Primary State", "Secondary State", "Source - How did you first hear about us?",
                      "Source (Family Form)", "Packages Recommended"],
              SUB: ["School", "Grade Level"], SD: ["School", "Grade Level", "School District"]}
CASES = {"Students:2049": (1, "Shifted School / Grade / District (FCPS · Longfellow MS · Online (Google))"),
         "Students:2068": (2, "Shifted School / Grade / District (FCPS · Spring Hill ES · Online (Google))"),
         "Students:2048": (3, "Shifted School / Grade / District (APS · Washington-Liberty HS · Referral (Friend))"),
         "Students:2069": (4, "School 'FCCPS' · Grade / District 'Other'"),
         "Students:2061": (5, "Marketing value in School District (Referral (Word of Mouth))"),
         "Students:2062": (6, "Marketing value in School District (Sibling of Current / Past Student)"),
         "Contacts:24": (7, "12-digit international phone"),
         "Contacts:3807": (8, "Phone 'na'"),
         "Contacts:6142": (9, "Empty contact: no name, placeholder email"),
         "Contacts:1844": (10, "State 'Distric' → D.C."),
         "Contacts:5610": (11, "Zip '9959' → '09959'"),
         "Students:1715": (12, "Percentile text '99th NRSP, 96th UP'"),
         "Students:2607": (13, "Long text over 2,000 characters"),
         "Pipelines:674": (14, "Package RAMP (not a label) + other packages")}
ITEMS_CSV = config.OUTPUT_DIR / "test_cases_items.csv"
RESULTS_CSV = config.OUTPUT_DIR / "test_cases_results.csv"
PY = sys.executable
TOOLS = Path(__file__).resolve().parent


def label_counts(api, models):
    out = {}
    for rel, cols in LABEL_COLS.items():
        m = models[rel]
        data = api.query(f"query {{ boards(ids: [{int(m.BOARD['board_id'])}]) {{ columns {{ id settings_str }} }} }}")
        by = {c["id"]: json.loads(c["settings_str"] or "{}") for c in data["boards"][0]["columns"]}
        for name in cols:
            cid = next(c["column_id"] for c in m.COLUMNS if c["name"] == name)
            labs = by.get(cid, {}).get("labels") or {}
            out[f"{m.BOARD['name']} · {name}"] = len([x for x in (labs.values() if isinstance(labs, dict) else labs) if x])
    return out


def run_tool(args):
    env = {**__import__("os").environ, "PYTHONIOENCODING": "utf-8"}
    r = subprocess.run([PY, "-u", str(TOOLS / args[0])] + args[1:], capture_output=True, text=True, env=env,
                       encoding="utf-8")
    print((r.stdout or "")[-1500:], (r.stderr or "")[-1500:])
    if r.returncode:
        raise SystemExit(f"{args[0]} failed ({r.returncode})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--yes", action="store_true", help="really delete + load (else only the offline checks)")
    ap.add_argument("--check-only", action="store_true", help="only read back and check what is loaded")
    a = ap.parse_args()
    api = MondayAPI(dry_run=False)
    models = {r: load_model(r) for r in RELS}
    results = []

    def ok(case, what, cond, got=""):
        results.append((case, what, "PASS" if cond else "FAIL", str(got)[:160]))

    before = label_counts(api, models)
    start = __import__("datetime").datetime.now().isoformat(timespec="seconds")
    per_item = []           # one load + one read-back match per record (user, 10 Dec: "shift items one by one")
    if a.yes and not a.check_only:
        run_tool(["migrate.py", "--reset", "--records", RECORDS, "--yes"])
    if a.yes or a.check_only:
        for rec in RECORDS.split(","):
            if not a.check_only:                                         # --check-only: read back, never load
                print(f"\n=== {rec}: load ===")
                run_tool(["migrate.py", "--records", rec, "--allow-missing-headers", "--yes"])
            print(f"=== {rec}: read back + match ===")
            run_tool(["verify_load.py", "--records", rec])
            vr = list(csv.DictReader(open(config.OUTPUT_DIR / "verify_report.csv", encoding="utf-8")))
            for board, iid in sorted({(r["board"], str(r["item_id"])) for r in vr}):    # one row per Monday item
                rows = [r for r in vr if r["board"] == board and str(r["item_id"]) == iid]
                bad = [f"{r['column']} (expected '{r['expected'][:40]}', Monday '{r['monday'][:40]}')"
                       for r in rows if r["ok"] != "ok"]
                per_item.append((rec, board, ", ".join(sorted({r["key"] for r in rows})), iid,
                                 sum(r["ok"] == "ok" for r in rows), sum(1 for r in rows if r["expected"].strip()),
                                 "; ".join(bad) or "—"))

    imap = {(r["board"], r["file"], r["ontraport_id"]): r["item_id"]
            for r in csv.DictReader(open(ITEM_MAP, encoding="utf-8"))}
    since = start
    if a.check_only:                                    # loads of these test records (first record → last record)
        recs = {(x.split(":")[0], x.split(":")[1]) for x in RECORDS.split(",")}
        loads = [r["loaded_at"] for r in csv.DictReader(open(config.CROSSWALK_CSV, encoding="utf-8-sig"))
                 if (r["file"], r["ontraport_id"]) in recs and r["loaded_at"]]
        since = min(loads)[:16] if loads else ""        # minute precision: the record's own log rows come first
    log = [r for r in csv.DictReader(open(config.MIGRATION_LOG_CSV, encoding="utf-8-sig"))
           if r["timestamp"] >= since]          # this run's rows only (--check-only: since the records' last load)
    ids_ = sorted(set(imap.values()), key=int)
    items = {}
    for i in range(0, len(ids_), 25):
        q = (f"query {{ items(ids: [{','.join(ids_[i:i + 25])}]) {{ id name updates(limit: 50) {{ text_body }} "
             "column_values { id text } } }")
        for it in api.query(q)["items"]:
            items[it["id"]] = it

    def col(rel, iid, name):
        cid = next(c["column_id"] for c in models[rel].COLUMNS if c["name"] == name)
        it = items.get(str(iid)) or {}
        return next(((cv["text"] or "").replace("\u200b", "") for cv in it.get("column_values", [])
                     if cv["id"] == cid), "")

    def item(board, file, oid):
        return imap.get((board, file, str(oid)))

    def logged(oid, typ, value_part=""):
        return any(r["ontraport_id"] == str(oid) and r["issue_type"] == typ and value_part.lower() in r["value"].lower()
                   for r in log)

    LN = "Legacy Note (Student)"
    # 1–3: shifted School / Grade / District (never-enrolled → subitem only; SD values in the subitem note, C20)
    for case, sid, sch, grade, dist in ((1, 2049, "FCPS", "Longfellow MS", "Online (Google)"),
                                         (2, 2068, "FCPS", "Spring Hill ES", "Online (Google)"),
                                         (3, 2048, "APS", "Washington-Liberty HS", "Referral (Friend)")):
        sub = item("Leads Pipeline — Subitems", "Students", sid)
        ok(case, "subitem created", bool(sub and str(sub) in items), sub)
        ok(case, "School blank", col(SUB, sub, "School") == "", col(SUB, sub, "School"))
        ok(case, "Grade Level blank", col(SUB, sub, "Grade Level") == "", col(SUB, sub, "Grade Level"))
        note = col(SUB, sub, LN)
        for v in (sch, grade, dist):
            ok(case, f"'{v}' in Legacy Note", v.lower() in note.lower(), note[:120])
            ok(case, f"'{v}' logged UNKNOWN_VALUE", logged(sid, "UNKNOWN_VALUE", v))
    # 4: FCCPS school; Grade / District 'Other'
    sub = item("Leads Pipeline — Subitems", "Students", 2069)
    ok(4, "School blank", col(SUB, sub, "School") == "", col(SUB, sub, "School"))
    ok(4, "'FCCPS' in Legacy Note", "fccps" in col(SUB, sub, LN).lower(), col(SUB, sub, LN)[:120])
    ok(4, "Grade Level = Other", col(SUB, sub, "Grade Level") == "Other", col(SUB, sub, "Grade Level"))
    ok(4, "School District 'Other' kept (C20 line, never-enrolled)", "school district: other" in col(SUB, sub, LN).lower())
    # 5–6: marketing source in School District; the school is fine
    for case, sid, src in ((5, 2061, "Referral (Word of Mouth)"), (6, 2062, "Sibling of Current / Past Student")):
        sd = item("Student Database", "Students", sid)
        ok(case, "Student DB item created", bool(sd and str(sd) in items), sd)
        ok(case, "School loads normally", col(SD, sd, "School") != "", col(SD, sd, "School"))
        ok(case, f"'{src}' in Legacy Note", src.lower() in col(SD, sd, LN).lower(), col(SD, sd, LN)[:120])
        ok(case, "logged UNKNOWN_VALUE", logged(sid, "UNKNOWN_VALUE", src))
        d = col(SD, sd, "School District")
        ok(case, "District = school's district (rev 9 B2) — not the marketing value", src.lower() not in d.lower(), d)
    # 7–8: phones
    for case, cid, raw in ((7, 24, "244 942 440 528"), (8, 3807, "na")):
        lead = item("Leads Pipeline", "Contacts", cid)
        ok(case, "family item created", bool(lead and str(lead) in items), lead)
        ph, note = col(LEADS, lead, "Primary Home Phone"), col(LEADS, lead, "Legacy Note (Family)")
        digits = rules.phone(raw)[0]
        in_note = digits.lower() in note.lower().replace(" ", "") or raw.lower() in note.lower()
        ok(case, "phone loaded only if Monday accepted it, else Legacy Note + INVALID_FORMAT",
           (ph != "" and not in_note) or (ph == "" and in_note and logged(cid, "INVALID_FORMAT")),
           f"column='{ph}' · in note={in_note}")
    # 9: placeholder email + no name
    lead = item("Leads Pipeline", "Contacts", 6142)
    ok(9, "item created with a fallback name", bool(lead and str(lead) in items),
       (items.get(str(lead)) or {}).get("name", "NOT CREATED"))
    ok(9, "Email blank", col(LEADS, lead, "Primary Email") == "", col(LEADS, lead, "Primary Email"))
    ok(9, "placeholder email in Legacy Note", "<contact's+e-mail>" in col(LEADS, lead, "Legacy Note (Family)").lower(),
       col(LEADS, lead, "Legacy Note (Family)")[:160])
    ok(9, "logged INVALID_FORMAT", logged(6142, "INVALID_FORMAT", "contact's"))
    # 10–11
    lead = item("Leads Pipeline", "Contacts", 1844)
    ok(10, "'Distric' → D.C. (B1 Primary State rule)", col(LEADS, lead, "Primary State") == "D.C.", col(LEADS, lead, "Primary State"))
    lead = item("Leads Pipeline", "Contacts", 5610)
    ok(11, "Zip '9959' → '09959'", col(LEADS, lead, "Primary Zipcode") == "09959", col(LEADS, lead, "Primary Zipcode"))
    # 12: percentile
    ts = item("Test Scores", "Students", 1715)
    ok(12, "Composite Percentile = 99", col(TS, ts, "Composite Percentile - Ac.SAT 1") in ("99", "99.0"),
       col(TS, ts, "Composite Percentile - Ac.SAT 1"))
    ok(12, "full text in Notes - Ac.SAT 1", "99th NRSP, 96th UP" in col(TS, ts, "Notes - Ac.SAT 1"),
       col(TS, ts, "Notes - Ac.SAT 1"))
    # 13: long text
    sub = item("Leads Pipeline — Subitems", "Students", 2607)
    txt = col(SUB, sub, "Student Concerns / Needs")
    ok(13, "column = first 1,900 chars + '… (full text in Updates)'", txt.endswith("… (full text in Updates)")
       and len(txt) <= 1930, f"{len(txt)} chars")
    ups = [u["text_body"] for u in (items.get(str(sub)) or {}).get("updates", [])]
    ok(13, "full text posted as an Update", any("Student Concerns / Needs — full text" in u for u in ups), f"{len(ups)} update(s)")
    # 14: RAMP
    lead = item("Leads Pipeline", "Contacts", 3866)
    pk = col(LEADS, lead, "Packages Recommended")
    ok(14, "RAMP not loaded, other packages loaded", "RAMP" not in pk and pk != "", pk)
    ok(14, "RAMP in Legacy Note", "ramp" in col(LEADS, lead, "Legacy Note (Family)").lower())
    ok(14, "logged UNKNOWN_VALUE", logged(3866, "UNKNOWN_VALUE", "RAMP"))
    # 15–16 offline (special row 900124 only in the workbook)
    ok(15, "offline: 'Directorâ€™s Office' repaired", rules.tidy("Directorâ€™s Office") == "Director’s Office",
       rules.tidy("Directorâ€™s Office"))
    e = rules.tidy("jane@mail.comÂ ")
    ok(15, "offline: email with 'Â' + hidden space cleaned and valid", rules.valid_email(e), repr(e))
    ok(15, "offline: phone '703-555-1234 x12' not a clean phone (→ Monday reject → Legacy Note)",
       not rules.phone("703-555-1234 x12")[1], rules.phone("703-555-1234 x12"))
    ok(15, "offline: '_x000D_' removed from notes", "_x000D_" not in rules.tidy("a_x000D_\nb"), rules.tidy("a_x000D_\nb"))
    ok(16, "offline: '2-30-2023' is not a date (→ blank + Legacy Note + INVALID_FORMAT)", rules.to_date("2-30-2023") is None)
    ok(16, "offline: 'Hamm MS' → Dorothy Hamm MS", "Hamm" in option_lists.school_label("Hamm MS", "")[0],
       option_lists.school_label("Hamm MS", ""))
    # global checks
    after = label_counts(api, models)
    ok("all", "no new label created (School, Grade, District, State, Source, Packages)", before == after,
       {k: (before[k], after[k]) for k in after if before.get(k) != after[k]} or "counts unchanged")
    mine = {s.split(":")[1] for s in RECORDS.split(",")} | {"3806", "3855", "3856", "3849", "120", "3866", "122", "5891"}
    notes = " ".join((cv["text"] or "") for it in items.values() for cv in it["column_values"]).replace("\u200b", "").lower()
    lost = [r for r in log if r["ontraport_id"] in mine and r["issue_type"] in ("UNKNOWN_VALUE", "INVALID_FORMAT")
            and r["value"] and r["value"].lower()[:30] not in notes]
    ok("all", "every UNKNOWN_VALUE / INVALID_FORMAT value of these records is in a Legacy Note", not lost,
       [(r["ontraport_id"], r["field"], r["value"][:40]) for r in lost][:5] or "all found")
    ok("all", "no API_ERROR for these records", not any(r["issue_type"] == "API_ERROR" and r["ontraport_id"] in mine
                                                         for r in log))

    with open(ITEMS_CSV, "w", newline="", encoding="utf-8") as f:          # read by migrated_items_report.py
        w = csv.writer(f)
        w.writerow(["record", "case", "case_title", "board", "ontraport_id", "item_id", "columns_matching",
                    "columns_with_value", "differences"])
        for row in per_item:
            w.writerow([row[0], *CASES.get(row[0], ("", ""))] + list(row[1:]))
    with open(RESULTS_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["case", "check", "result", "detail", "checked_at"])
        for row in results:
            w.writerow(list(row) + [start])
    if per_item:
        print("\n### Each record loaded and matched on its own\n")
        print("| Record | Board | Ontraport ID | Monday item | Columns matching | Columns with a value | Differences |")
        print("|---|---|---|---|---|---|---|")
        for row in per_item:
            print("| " + " | ".join(str(x).replace("|", "/") for x in row) + " |")
    print("\n| Case | Check | Result | Monday / detail |\n|---|---|---|---|")
    for case, what, res, got in results:
        print(f"| {case} | {what} | {'✅' if res == 'PASS' else '❌'} {res} | {str(got).replace('|', '/')} |")
    n_fail = sum(1 for r in results if r[2] == "FAIL")
    print(f"\n{len(results) - n_fail} PASS · {n_fail} FAIL")


if __name__ == "__main__":
    with runlog.capture("test_cases.py " + " ".join(sys.argv[1:]) + " — data mismatch / rule-breaking cases"):
        main()
