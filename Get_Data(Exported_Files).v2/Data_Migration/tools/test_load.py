"""TEST LOAD of 1–2 families — proves the whole path end to end on the testing account, following the
Developer Migration Guide exactly for every column it writes.

    python Data_Migration/tools/test_load.py                     # preview (no API writes)
    python Data_Migration/tools/test_load.py --yes               # load 2 families
    python Data_Migration/tools/test_load.py --yes --families 1 --contact-id 3863
    python Data_Migration/tools/test_load.py --reset --yes       # delete everything this script loaded

Path: Leads item (group = Stage, C17) → its students as subitems (L2) → Student Database items (L3) →
Family Database item (L4) → links K1–K4 (L6, one side only) → notes as Updates (L7, C16).
IDs: Account / Student IDs are generated over ALL records (C14), so they are the real IDs.
Input = our data cleaned through Data_Cleaning Step 3 (config.INPUT_FILES).
Only the columns listed by the script are written (each by its guide row); all others stay empty in this
test — nothing is guessed. The full staging builders (TASKS C1–C10) replace this script.
Outputs: output/crosswalk.csv (tab 8: one row per export row), output/migration_log.csv,
output/item_map.csv (every Monday item created — used for --reset / resume).
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import config                                                       # noqa: E402
from core import ids, legacy_builder as LB, logbook, rules, stage_map  # noqa: E402
from core.families import build_families                            # noqa: E402
from core.monday_api import (MondayAPI, MondayAPIError, change_multiple_column_values,  # noqa: E402
                             create_item, create_subitem, create_update)
from core.monday_values import value as mvalue                      # noqa: E402
from core.readers import read_all                                   # noqa: E402
from tools.monday_ids import assert_profile                         # noqa: E402
from tools.monday_setup import load_model                           # noqa: E402

LEADS, SUB, SD, FD = ("Leads_Pipeline/model.py", "Leads_Pipeline/model_subitems.py",
                      "Student_Database/model.py", "Family_Database/model.py")
ENROLLED = ids.ENROLLED
ACTIVE_STAGES = ["Lead", "Inquiry Call Booked", "Inquiry Completed", "Evaluation Scheduled",
                 "Evaluation Completed – Results Meeting Not Yet Scheduled", "Results Meeting Scheduled",
                 "Results Meeting Completed – Decision Pending"]
ITEM_MAP = config.OUTPUT_DIR / "item_map.csv"


def first(*values):
    for v in values:
        if not rules.blank(v):
            return str(v).strip()
    return ""


def c8(fam, contact_col, copies, log, field):
    """C8: Contact value wins; copies fill blanks (Pipelines first, then Students); both filled and different → CONFLICT."""
    cval = fam.contact.get(contact_col, "").strip()
    copy_vals = []
    for file, col in copies:
        rows = fam.pipelines if file == "Pipelines" else fam.students
        copy_vals += [r.get(col, "").strip() for r in rows if r.get(col, "").strip()]
    if cval:
        if any(v.lower() != cval.lower() for v in copy_vals):
            log("7", "Contacts", fam.contact_id, "CONFLICT", f"{field}: a copy differs from the Contacts value",
                field=field, value=cval)
        return cval
    return copy_vals[0] if copy_vals else ""


# ── B1 #1 / B3 #1 item name ─────────────────────────────────────────────────
def family_name(fam):
    """Contacts 'Name'. If blank: 'First Name' + ' ' + 'Last Name'. If still blank: 'Parent of ' + the name of
    the family's first student."""
    c = fam.contact
    name = first(c.get("Name"), f"{c.get('First Name', '').strip()} {c.get('Last Name', '').strip()}".strip())
    if name:
        return name
    if fam.students:
        s = fam.students[0]
        return "Parent of " + f"{s.get('First Name', '').strip()} {s.get('Last Name', '').strip()}".strip()
    return ""


# ── C17 STAGE MAP ───────────────────────────────────────────────────────────
def stage_from(stage, status, eval_date):
    """Rows 3–12 for one (Pipeline Stage, Pipeline Status) pair."""
    if stage == "Enrolled" or status == "Closed - Won":
        return "Enrolled"
    if stage == "Delayed enrollment":
        return "Maybe Later"
    if stage == "Did not proceed" or status == "Closed - Lost":
        return "Dead"
    if stage == "Gameplan meeting":
        return "Results Meeting Completed – Decision Pending" if status == "Done" else "Results Meeting Scheduled"
    if stage in ("Assessment", "Practice test", "Trial hour"):
        if status == "Done" or (eval_date and eval_date < config.MIGRATION_DATE):
            return "Evaluation Completed – Results Meeting Not Yet Scheduled"
        return "Evaluation Scheduled"
    return {"Inquiry Qualified": "Inquiry Completed", "Lead call (Booked In)": "Inquiry Call Booked",
            "Inbound lead (Not booked)": "Lead"}.get(stage)


def last_activity(fam):
    """C17 row 19 LAST ACTIVITY DATE."""
    dates = [rules.to_date(fam.contact.get("Last Activity"))]
    for p in fam.pipelines:
        dates += [rules.to_date(p.get("Last Activity")), rules.to_date(p.get("Date & Time Initiated"))]
        d = rules.to_date(p.get("Date Added"))
        dates.append(None if rules.is_bulk_import("Pipelines", d) else d)
    for s in fam.students:
        dates.append(rules.to_date(s.get("Last Activity")))
    for file, rows in (("Contacts", [fam.contact]), ("Pipelines", fam.pipelines), ("Students", fam.students)):
        sep = config.NOTE_SEPARATOR[file].strip()
        for row in rows:
            dates += [rules.to_date(x.strip()) for x in row.get("Note Created Date", "").split(sep)]
    dates = [d for d in dates if d]
    return max(dates) if dates else rules.unix_to_date(fam.contact.get("Date Added (Unix)"))


def evaluation_date(students):
    """B1 #18: earliest 'Assessment 1' (else 'Assessment 1 old') among the family's students."""
    ds = [rules.to_date(first(s.get("Assessment 1"), s.get("Assessment 1 old"))) for s in students]
    ds = [d for d in ds if d]
    return min(ds) if ds else None


def c17_stage(fam):
    """Returns (stage, aged_date or None) — from core/stage_map.py (C17 rows 1–19, the single implementation)."""
    res = stage_map.stage_for_family(fam)
    return res.stage, res.aged_date


# ── C16 Notes → Updates (+ NOTES TABLE) ─────────────────────────────────────
def squash(t):
    return re.sub(r"\s+", "", str(t)).lower()


def all_notes_updates(row, file, log, rid):
    """C16 step 1."""
    sep = config.NOTE_SEPARATOR[file].strip()
    split = lambda v: [x.strip() for x in v.split(sep)] if v.strip() else []
    notes = split(row.get("All Notes", ""))
    authors, created, types = (split(row.get(c, "")) for c in ("Note Author", "Note Created Date", "Note Type"))
    if not notes:
        return []
    if not (len(notes) == len(authors) == len(created) == len(types)):
        log("7", file, rid, "NOTES_NOT_SPLIT", f"{len(notes)}/{len(authors)}/{len(created)}/{len(types)} parts")
        return [(None, "[Ontraport notes]\n" + row["All Notes"].strip())]
    out = []
    for n, a, d, t in zip(notes, authors, created, types):
        dd = rules.to_date(d)
        head = " · ".join(x for x in [dd.strftime("%m/%d/%Y") if dd else "", a, t] if x)
        out.append((dd, (f"[{head}]\n" if head else "") + n))
    return out


def table_update(text, header, inside=()):
    """NOTES TABLE rows 2–8: post '[header]\\n<text>' unless the text is already inside one of `inside`."""
    if rules.blank(text):
        return []
    if any(squash(text) in squash(h) for h in inside if h):
        return []
    return [(None, f"{header}\n{text.strip()}")]


def family_updates(fam, log):
    """Contacts + Pipelines notes → the family's Leads item (C16 step 5)."""
    c = fam.contact
    ups = all_notes_updates(c, "Contacts", log, fam.contact_id)                                     # table row 1
    ups += table_update(c.get("MCL Imported Notes"), "[MCL import]")                               # row 2 (always)
    ups += table_update(c.get("TCM Import Notes"), "[TCM import]", [c.get("All Notes")])          # row 3
    for p in fam.pipelines:
        ups += all_notes_updates(p, "Pipelines", log, p["ID"])                                     # row 1
        ups += table_update(p.get("TCM Import Notes"), "[TCM import]", [p.get("All Notes")])      # row 4
        ups += table_update(p.get("TCM Import All Notes"), "[TCM import]", [p.get("All Notes")])  # row 5
        ups += table_update(p.get("TCM Last Notes"), "[TCM import]",                              # row 6
                            [p.get("All Notes"), p.get("TCM Import All Notes")])
        ups += table_update(p.get("Last Note"), "[Last note]", [p.get("All Notes")])              # row 8
    return ups


def student_updates(s, log):
    ups = all_notes_updates(s, "Students", log, s["ID"])                                          # row 1
    ups += table_update(s.get("TCM Imported Notes"), "[TCM import]", [s.get("All Notes")])        # row 7
    ups += table_update(s.get("Last Note"), "[Last note]", [s.get("All Notes")])                  # row 8
    return ups


def dedupe_sort(updates):
    """C16 3–4: never the same text twice on an item; oldest first, undated first."""
    seen, out = set(), []
    for d, body in updates:
        if squash(body) not in seen:
            seen.add(squash(body))
            out.append((d, body))
    return sorted(out, key=lambda x: (x[0] is not None, x[0] or 0))


# ── column values written in this test (each by its guide row) ──────────────
def leads_values(fam, account_id, lead_created, has_fd_item, log):
    c = fam.contact
    stage, aged = c17_stage(fam)
    city = c8(fam, "City", [("Pipelines", "Primary Contact City")], log, "Primary City")          # B1 #51
    if city.strip().lower() in ("mclean", "mc lean"):
        city = "McLean"
    return {
        "Account ID": account_id,                                                                  # B1 #2 / C14
        "Stage": stage,                                                                            # B1 #5 / C17
        "Lead Created Date": lead_created,                                                         # B1 #16
        "Inquiry Date": ids.inquiry_date(fam.pipelines),                                           # B1 #17
        "Evaluation Date(s)": evaluation_date(fam.students),                                       # B1 #18
        "Aged Date": aged,                                                                         # B1 #23
        "Primary First Name": c8(fam, "First Name", [("Pipelines", "Primary Contact First Name"),   # B1 #36
                                                    ("Students", "Primary Contact First Name")], log, "Primary First Name"),
        "Primary Last Name": c8(fam, "Last Name", [("Pipelines", "Primary Contact Last Name"),      # B1 #37
                                                  ("Students", "Primary Contact Last Name")], log, "Primary Last Name"),
        "Primary Email": rules.email(c8(fam, "Email", [("Pipelines", "Primary Contact Email"),      # B1 #39
                                                      ("Students", "Primary Contact Email")], log, "Primary Email")),
        "Primary Mobile Phone": rules.phone(c8(fam, "SMS Number", [("Pipelines", "Primary Contact SMS Number"),  # B1 #43
                                                                  ("Students", "Primary Contact SMS Number")],
                                               log, "Primary Mobile Phone"))[0],
        "Primary City": city,                                                                      # B1 #51
        "Primary Zipcode": rules.zipcode(c8(fam, "Zip Code", [("Pipelines", "Primary Contact Zip Code")],  # B1 #53
                                            log, "Primary Zipcode")),
        "Secondary First Name": c8(fam, "First Name (2)", [("Pipelines", "Secondary Contact First Name"),  # B1 #59
                                                          ("Students", "Secondary Contact First Name")], log, "Secondary First Name"),
        "Secondary Last Name": c8(fam, "Last Name (2)", [("Pipelines", "Secondary Contact Last Name"),     # B1 #60
                                                        ("Students", "Secondary Contact Last Name")], log, "Secondary Last Name"),
        "Secondary Email": rules.email(c8(fam, "Email (2)", [("Pipelines", "Secondary Contact Email"),     # B1 #62
                                                            ("Students", "Secondary Contact Email")], log, "Secondary Email")),
        "Legacy Note (Family)": LB.note(LB.leads_lines(fam, has_fd_item)),                         # B1 #136 / tab 7
        "Legacy Contact ID": fam.contact_id,                                                       # B1 #139
        "Legacy Unique ID": c.get("Unique ID", ""),                                                # B1 #140
        "Legacy Pipeline ID(s)": ", ".join(p["ID"] for p in fam.pipelines),                        # B1 #141
    }


def student_stage(s):
    """B1b #2."""
    return {"Lead": "Lead", "Gameplan": "Results Meeting", "Trial or Assessment": "Trial or Evaluation",
            "Lost": "Lost"}.get(s.get("Student Status", ""), "Enrolled" if s.get("Student Status") in ENROLLED else "")


def subitem_values(s):
    return {"Student Stage": student_stage(s),                                                     # B1b #2
            "Evaluation 1 Date": rules.to_date(first(s.get("Assessment 1"), s.get("Assessment 1 old"))),  # B1b #13
            "Legacy Note (Student)": LB.note(LB.subitem_lines(s))}                                 # B1b #20 / tab 7


def student_db_values(s, student_id):
    status = {"Current Student": "Active", "Past Student": "Inactive", "Graduate": "Graduate"}[s["Student Status"]]
    return {"First Name": s.get("First Name"), "Last Name": s.get("Last Name"),                    # B2 #2, #3
            "Student ID": student_id,                                                              # B2 #4 / C14
            "Status": status,                                                                      # B2 #6
            "Birthday": rules.to_date(s.get("DOB")),                                               # B2 #10
            "Student Email": rules.email(s.get("Email")),                                          # B2 #14
            "Enrolled Date": rules.to_date(s.get("Enrolled")),                                     # B2 #67
            "Legacy Note (Student)": LB.note(LB.student_db_lines(s)),                              # B2 #127 / tab 7
            "Legacy Student Record ID": s["ID"],                                                   # B2 #130
            "Legacy Unique ID": s.get("Unique ID")}                                                # B2 #131


# ── item map (resume / reset) ───────────────────────────────────────────────
def map_item(board, item_id, file, ontraport_id):
    ITEM_MAP.parent.mkdir(parents=True, exist_ok=True)
    new = not ITEM_MAP.exists()
    with open(ITEM_MAP, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["board", "item_id", "file", "ontraport_id"])
        w.writerow([board, item_id, file, ontraport_id])


def reset(api, yes, extra_ids):
    """Delete every item this script created (item_map.csv) + extra ids; then clear the output files."""
    items = []
    if ITEM_MAP.exists():
        items = [r["item_id"] for r in csv.DictReader(open(ITEM_MAP, encoding="utf-8")) if r["board"] != "Leads Pipeline — Subitems"]
    items += extra_ids
    print(f"{'Deleting' if yes else 'Would delete'} {len(items)} item(s) (subitems go with their Leads item): {items}")
    if not yes:
        return
    for iid in items:
        try:
            api.query(f"mutation {{ delete_item(item_id: {int(iid)}) {{ id }} }}")
        except MondayAPIError as e:
            print(f"  {iid}: {str(e)[:150]}")
    for p in (ITEM_MAP, config.CROSSWALK_CSV, config.MIGRATION_LOG_CSV):
        if p.exists():
            p.unlink()
    print("Deleted; item_map / crosswalk / migration_log cleared.")


# ── load ────────────────────────────────────────────────────────────────────
def build(api, fams, n, contact_id, yes):
    models = {r: load_model(r) for r in (LEADS, SUB, SD, FD)}
    log = (lambda *a, **k: logbook.log(*a, **k)) if yes else (lambda *a, **k: None)
    account, lead_created = ids.account_ids(fams)                 # C14 over ALL Leads items
    student_id = ids.student_ids(fams)                            # C14 over ALL Student Database items
    if contact_id:
        chosen = [fams.families[contact_id]]
    else:                                                         # families with pipelines, enrolled students, notes
        chosen = [f for f in fams.families.values()
                  if f.pipelines and any(s.get("Student Status") in ENROLLED for s in f.students)
                  and f.contact.get("All Notes", "").strip()][:n]
    col = {r: {c["name"]: c for c in m.COLUMNS} for r, m in models.items()}
    written = {}

    def cv(rel, vals):
        out = {}
        for name, v in vals.items():
            c = col[rel].get(name)
            if not c or not c["column_id"]:
                raise SystemExit(f"Column {name!r} has no column_id in {rel} — run monday_setup.py sync")
            j = mvalue(c["monday_type"], v)
            if j is not None:
                out[c["column_id"]] = j
                written.setdefault(models[rel].BOARD["name"], set()).add(name)
        return out

    def run(mut):
        if not yes:
            return None
        try:
            return api.query("mutation { m: " + mut + " }").get("m")
        except MondayAPIError as e:
            log("9", "", "", "API_ERROR", str(e)[:500])
            print("  API_ERROR:", str(e)[:300])
            return None

    for fam in chosen:
        acc = account[fam.contact_id]
        has_fd = any(s.get("Student Status") in ENROLLED for s in fam.students)
        lv = leads_values(fam, acc, lead_created[fam.contact_id], has_fd, log)
        name = family_name(fam)
        print(f"\nFamily {fam.contact_id}: {name!r} · {acc} · Stage {lv['Stage']} · {len(fam.pipelines)} pipeline(s) · "
              f"{len(fam.students)} student(s)")
        r = run(create_item(models[LEADS].BOARD["board_id"], models[LEADS].BOARD["groups"][lv["Stage"]], name,
                            cv(LEADS, lv)))
        lead_id = r and r["id"]
        if yes and lead_id:
            map_item("Leads Pipeline", lead_id, "Contacts", fam.contact_id)
            logbook.record("Contacts", fam.contact_id, "LOADED", "Leads Pipeline", lead_id, account_id=acc)
            for p in fam.pipelines:                               # tab 8: one crosswalk row per Pipelines row
                logbook.record("Pipelines", p["ID"], "LOADED", "Leads Pipeline", lead_id, account_id=acc)
        print(f"  Leads item: {lead_id or '(preview)'}")

        sd_ids, sub_ids = {}, {}
        for s in fam.students:
            sub_name = first(f"{s.get('First Name', '').strip()} {s.get('Last Name', '').strip()}".strip(),
                             f"Student {s['ID']}")                 # B1b #1
            r = run(create_subitem(lead_id, sub_name, cv(SUB, subitem_values(s)))) if lead_id else None
            sub_ids[s["ID"]] = r and r["id"]
            if yes and sub_ids[s["ID"]]:
                map_item("Leads Pipeline — Subitems", sub_ids[s["ID"]], "Students", s["ID"])
            if s.get("Student Status") in ENROLLED:
                sd_name = f"{s.get('First Name', '').strip()} {s.get('Last Name', '').strip()}".strip()  # B2 #1
                dv = student_db_values(s, student_id[s["ID"]])
                r = run(create_item(models[SD].BOARD["board_id"], models[SD].BOARD["groups"][dv["Status"]],
                                    sd_name, cv(SD, dv)))
                sd_ids[s["ID"]] = r and r["id"]
                if yes and sd_ids[s["ID"]]:
                    map_item("Student Database", sd_ids[s["ID"]], "Students", s["ID"])
            if yes and sub_ids[s["ID"]]:                         # tab 8: one crosswalk row per Students row
                logbook.record("Students", s["ID"], "LOADED", "Leads Pipeline — Subitems", sub_ids[s["ID"]],
                               lead_id, account_id=acc, student_id=student_id.get(s["ID"], ""))
            print(f"  student {s['ID']} {sub_name!r} ({s.get('Student Status')}): subitem {sub_ids[s['ID']] or '-'}"
                  + (f", Student DB {sd_ids.get(s['ID']) or '(preview)'} {student_id[s['ID']]}"
                     if s.get("Student Status") in ENROLLED else ""))

        fd_id = None
        if has_fd:                                                # B3 / L4
            fstatus = "Active" if any(s.get("Student Status") == "Current Student" for s in fam.students) else "Inactive"
            r = run(create_item(models[FD].BOARD["board_id"], models[FD].BOARD["groups"][fstatus], name,
                                cv(FD, {"Account ID": acc, "Family Status": fstatus})))   # B3 #1, #2, #3
            fd_id = r and r["id"]
            if yes and fd_id:
                map_item("Family Database", fd_id, "Contacts", fam.contact_id)
            print(f"  Family DB item: {fd_id or '(preview)'} ({fstatus})")

        links = []                                                # L6 — written from ONE side (tab 5)
        if fd_id and lead_id:
            links.append((FD, fd_id, {"Leads Pipeline": [lead_id]}))                                # K1
        for sid, item in sd_ids.items():
            if item:
                v = {"Leads Pipeline": [lead_id]}                                                    # K3
                if fd_id:
                    v["Family Database"] = [fd_id]                                                   # K2
                if sub_ids.get(sid):
                    v["Leads Student Row"] = [sub_ids[sid]]                                          # K4
                links.append((SD, item, v))
        for rel, item, v in links:
            run(change_multiple_column_values(models[rel].BOARD["board_id"], item, cv(rel, v)))
        print(f"  links written: {len(links)}")

        ups = dedupe_sort(family_updates(fam, log))               # L7 / C16
        for _d, body in ups:
            run(create_update(lead_id, body)) if lead_id else None
        n_student = 0
        for s in fam.students:
            target = sd_ids.get(s["ID"]) or sub_ids.get(s["ID"])  # Student DB item, else subitem (C16 step 5)
            for _d, body in dedupe_sort(student_updates(s, log)):
                n_student += 1
                run(create_update(target, body)) if target else None
        print(f"  Updates: {len(ups)} on the Leads item, {n_student} on student items")

    print("\nColumns written in this TEST (all others intentionally empty until the full builders exist):")
    for b, cols in written.items():
        print(f"  {b}: {', '.join(sorted(cols))}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--yes", action="store_true")
    ap.add_argument("--families", type=int, default=2)
    ap.add_argument("--contact-id")
    ap.add_argument("--reset", action="store_true", help="delete the items this script loaded")
    ap.add_argument("--delete-items", default="", help="extra item ids to delete with --reset (comma-separated)")
    a = ap.parse_args()
    api = MondayAPI(dry_run=False)
    ws = config.workspace_id()
    if not ws:
        saved = config.MIGRATION_DIR / "monday_workspace.json"
        ws = json.loads(saved.read_text(encoding="utf-8")).get(config.ENVIRONMENT) if saved.exists() else None
    assert_profile(api, ws)                                       # never write with another account's IDs
    if a.reset:
        reset(api, a.yes, [x.strip() for x in a.delete_items.split(",") if x.strip()])
        return
    fams = build_families(read_all())
    build(api, fams, a.families, a.contact_id, a.yes)


if __name__ == "__main__":
    main()
