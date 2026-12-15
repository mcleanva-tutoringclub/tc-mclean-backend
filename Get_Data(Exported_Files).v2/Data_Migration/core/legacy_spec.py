"""Legacy data spec = guide tab 7 'LEGACY & SKIP' (Updated_MigrationCriteria, guide 12/09/26 rev 9).

Rev 9 ships tab 7 as a real file (config.LEGACY_SKIP_CSV); the lines, labels and ORDER below are copied from it:
Leads 20 lines · subitem 3 · Student Database 14. core/legacy_builder.py writes them (and reads tab 7 'NOT MIGRATED'
directly for check 20). Rev 9 changes vs the 24 Nov version: Leads line 2 also covers a family with no pipeline
(Contacts 'Pipeline Stage' + 'Pipeline Status'); new Leads 18 'Package Agreed (old)' and 19 'Older pipeline …' (C9);
new Student Database 12 'Pronouns' and 13 practice attempts 5–6; Preferred Start Date = latest pipeline that has one.
Lines that appear ONLY in the Final Boards (not in tab 7) are kept in PENDING_FINAL_BOARDS_ONLY —
not written until Bilal confirms.

Two kinds of legacy data:
  LEGACY_NOTE    lines written into a board's 'Legacy Note' Long Text column (rule C15):
                 '<label>: <value>', one line per NON-BLANK value, in THIS order, line breaks between.
  LEGACY_COLUMNS hidden '(Legacy)' / 'Legacy …' columns (own column, shown only in 'Legacy Info' view).

LEGACY_NOTE entry: (tab7 #, label, source file, Ontraport field(s), condition / how, where decided).
A label containing '{n}' is written once per attempt number n.
The staging builders must use this module, never retype labels.
"""

# ── LEGACY NOTE lines — guide tab 7, in tab-7 order ─────────────────────────
LEGACY_NOTE = {
    # Leads Pipeline → 'Legacy Note (Family)' — tab 7: 20 lines (rev 9)
    "Leads Pipeline": [
        (1, "Family Status (Ontraport)", "Contacts", ["Family Status"], "original Ontraport value", "tab7 #1, F1 #1, B3 #3"),
        (2, "Pipeline (Ontraport)", "Pipelines", ["Pipeline Stage", "Pipeline Status"],
         "one line per pipeline of the family: '<Stage> / <Status>'", "tab7 #2, C17 last row, F1 #2"),
        (2, "Pipeline (Ontraport)", "Contacts", ["Pipeline Stage", "Pipeline Status"],
         "ONLY if the family has no pipeline (rev 9)", "tab7 #2"),
        (3, "Title", "Contacts", ["Title"], "only when 'Occupation' is filled (otherwise Title → Primary Occupation)",
         "tab7 #3, B1 #49, Contacts map #9"),
        (4, "Title (2)", "Contacts", ["Title (2)"], "always", "tab7 #4, B1 #70, Contacts map #35"),
        (5, "Preferred Communication", "Contacts", ["Preferred Communication"], "always", "tab7 #5, F1 #5"),
        (5, "Preferred Communication (2)", "Contacts", ["Preferred Communication (2)"], "always", "tab7 #5, F1 #5"),
        (6, "Team Assist", "Pipelines", ["Team Assist"], "per pipeline", "tab7 #6, F1 #6, Pipelines map #4"),
        (7, "Calendly Booking Details", "Pipelines", ["Calendly Booking Details"],
         "full text, per pipeline (its date also feeds Inquiry Date, C6)", "tab7 #7, F1 #7, Pipelines map #7"),
        (8, "Other Staff Attending", "Pipelines", ["Who else attended / visited? (Check all that apply):"],
         "only names that are not Monday users (today 'Amber')", "tab7 #8, B1 #108, F1 #8"),
        (9, "TCM Entry #", "Pipelines", ["TCM Entry Number"], "per pipeline", "tab7 #9, F1 #9, Pipelines map #113"),
        (9, "TCM Entry #", "Students", ["TCM Entry Number"], "per student of the family (same series)",
         "tab7 #9, F1 #9, Students map #204"),
        (10, "Next Steps Duration", "Pipelines", ["Duration of Next Steps Meeting"], "per pipeline",
         "tab7 #10, F1 #14, Pipelines map #59"),
        (10, "Next Steps Duration", "Students", ["PL: Duration of Next Steps Meeting"], "per student of the family",
         "tab7 #10, F1 #14, Students map #198"),
        (11, "Date Modified (Ontraport)", "Contacts", ["Date Modified"], "date only (C4)", "tab7 #11, F1 #10, Contacts map #133"),
        (12, "Pipeline Date Modified (Ontraport)", "Pipelines", ["Date Modified"],
         "LATEST pipeline only (C9), date only (C4)", "tab7 #12, Pipelines map #120"),
        (13, "Student Full Name (Ontraport)", "Contacts", ["Student Full Name"], "always", "tab7 #13, F1 #11, Contacts map #145"),
        (14, "Contact Tags (Ontraport)", "Contacts", ["Contact Tags"],
         "ONLY families without a Family Database item (never enrolled)", "tab7 #14, B3 #5, F1 #12"),
        (15, "Preferred Start Date", "Pipelines", ["Preferred Start Date"],
         "latest pipeline that has one (a date, MM/DD/YYYY)", "tab7 #15, B1b #10 rule 4"),
        (16, "Did Not Enroll", "Students", ["Did Not Enroll"],
         "ONLY when Dead Date came from Students 'Did Not Enroll' (no Closed - Lost pipeline)", "tab7 #16, B1 #22"),
        (17, "Best Time to Call (Ontraport)", "Pipelines",
         ["Web Inquiry - Best time to call", "Web Inquiry - Best time to call (old)"],
         "ONLY when no morning/afternoon/evening/night word is found", "tab7 #17, B1 #97"),
        (18, "Package Agreed (old)", "Pipelines", ["Package Agreed (old)"],
         "ONLY when 'Package Purchased' is also filled and different (rev 9)", "tab7 #18, B1 #120"),
        (19, "Older pipeline <Pipelines ID> – <export column>", "Pipelines", ["(every one-value Leads source)"],
         "older pipeline's non-blank value that differs from the value loaded (C9, rev 9)", "tab7 #19, C9"),
        # 20: unknown label / rejected phone or date / C25 → RULE_LINES, added by the builders
    ],
    # Subitem → 'Legacy Note (Student)' (B1b #20) — tab 7: 3 lines
    "Leads Pipeline — Subitems": [
        (1, "First TLC Meeting", "Students",
         ["First TLC Meeting", "First TLC Meeting Duration", "First TLC Meeting Duration (text)"],
         "'<date> (<duration>)' — duration from 'Duration', else '(text)'", "tab7 #1, F1b #1, OQ #11"),
        # 2: C20 — never-enrolled students: '<Student Database column name>: <value>' for every value that
        #    belongs to a Student Database column (built from Student_Database/model.py, in board order)
        # 3: unknown labels → RULE_LINES
    ],
    # Student Database → 'Legacy Note (Student)' (B2 #128) — tab 7: 14 lines (rev 9)
    "Student Database": [
        (1, "First TLC Meeting", "Students",
         ["First TLC Meeting", "First TLC Meeting Duration", "First TLC Meeting Duration (text)"],
         "'<date> (<duration>)'", "tab7 #1"),
        (2, "Success Coach (former)", "Students", ["Student Success Coach", "Academic Coach"],
         "names of former staff (all names in the export)", "tab7 #2, F2 #1, Data Facts, B3 #7"),
        (3, "Program / Subject", "Students", ["Program / Subject"], "always", "tab7 #3, F2 #2, Students map #212"),
        (4, "Program Start Date", "Students", ["Program Start Date"], "date only (C4)", "tab7 #4, F2 #2, Students map #213"),
        (5, "Student Identifier (Ontraport)", "Students", ["Student Identifier"], "always", "tab7 #5, F2 #3"),
        (6, "Date Modified (Ontraport)", "Students", ["Date Modified"], "date only (C4)", "tab7 #6, F2 #4"),
        (7, "Date Added (Ontraport)", "Students", ["Date Added"], "raw value, date only (C4)", "tab7 #7, F2 #4"),
        (8, "Date Student Added (Ontraport)", "Students", ["Date Student Added"], "date only (C4)", "tab7 #8, F2 #4"),
        (9, "Student Tags (Ontraport)", "Students", ["Student Tags"],
         "only tags removed in Michelle's review (none today → no line)", "tab7 #9, F2 #6"),
        (10, "ACT Essay (actual, attempt {n})", "Students", ["Essay - Ac.ACT 1", "Essay - Ac.ACT 2", "Essay - Ac.ACT 3"],
         "per attempt n, only scores above 0", "tab7 #10, F2 #7, F4"),
        (11, "ACT Essay (practice, attempt {n})", "Students",
         ["Essay - Pr.ACT 1", "Essay - Pr.ACT 2", "Essay - Pr.ACT 3", "Essay - Pr.ACT 4", "Essay - Pr.ACT 5",
          "Essay - Pr.ACT 6"], "per attempt n, only scores above 0", "tab7 #11, F4"),
        (12, "Pronouns", "Students", ["Pronouns"], "ONLY when the value was mapped to 'Other' (rev 9)", "tab7 #12, B2 #6"),
        (13, "<export column>", "Students", ["28 practice-attempt 5–6 columns"],
         "only if a value appears (rev 9; not columns any more)", "tab7 #13, B4"),
        # 14: unknown labels / C25 → RULE_LINES
    ],
    # Family Database, Test Scores, College Planning: no Legacy Note column (F3/F4/F5).
}

# Lines any builder adds at the END of the note (tab 7 Leads #18, subitem #3, Student DB #12):
RULE_LINES = {
    "C3": "phone Monday rejects → '<column name>: <value>' + INVALID_FORMAT",
    "C4": "date Monday rejects → '<column name>: <value>' + log",
    "C12": "value that is not a label → '<Ontraport field name>: <value>' + UNKNOWN_VALUE",
    "C20": "never-enrolled student → subitem: '<Student Database column name>: <value>'",
    "C25": "value that fails the pre-check (email / link / phone / date) or that Monday rejects → left out, '<Ontraport field name>: <value>' + INVALID_FORMAT",
    "check 20": "tab 7 NOT MIGRATED column marked always empty / No / test that has a value → '<export column>: <value>' + UNKNOWN_VALUE",
}

# In the Final Boards LEGACY NOTE sections but NOT in guide tab 7 → not written until Bilal confirms.
PENDING_FINAL_BOARDS_ONLY = [
    # (the Contacts 'Pipeline Stage / Status' line is no longer pending: tab 7 rev 9 line 2 includes it)
    ("Leads Pipeline", "Pipeline Tags (Ontraport)", "Pipelines", ["Pipeline Tags"],
     "F1 #12 'tags not kept after review'; not in tab 7 (all 4 tags are kept as options today → no effect)"),
    ("Student Database", "Reason Student Left", "Students", ["Reason Student Left"],
     "F2 #5 'only if Harrison rejects a proposed merge for one of the 12 students'; not in tab 7 (B2 #74 merges it)"),
]

# ── LEGACY (hidden) COLUMNS — own column, 'Legacy Info' view only ───────────
LEGACY_COLUMNS = {
    "Leads Pipeline": [
        ("Director (Legacy)", "Pipelines", ["Owner"], "B1 #10"),
        ("Inquiry Owner (Legacy)", "Pipelines", ["Responsible Team Member"], "B1 #12"),
        ("Meeting Lead (Legacy)", "Pipelines", ["Meeting Lead:"], "B1 #107"),
        ("Guardian Info & Emergency Release Form (link) (Legacy)", "Students",
         ["Family Information & Emergency Release Form"], "B1 #137, Students map #1"),
        ("Family Info Form (Prefill) (Legacy)", "Contacts", ["SYS | Unformatted Prefill Link"], "B1 #138, Contacts map #144"),
        ("Legacy Contact ID", "Contacts", ["Contact ID"], "B1 #139, Contacts map #131"),
        ("Legacy Unique ID", "Contacts", ["Unique ID"], "B1 #140, Contacts map #132"),
        ("Legacy Pipeline ID(s)", "Pipelines", ["ID"], "B1 #141, Pipelines map #118"),
        ("Legacy Lead #", "Students", ["MCL Lead Number", "Lead Number"], "B1 #142, Students map #203/#219, OQ #4"),
        ("Legacy Prospect #", "Students", ["Prospect Number"], "B1 #143, Students map #218, OQ #3"),
    ],
    "Student Database": [
        ("Student Info Form (link) (Legacy)", "Students", ["Student Information Form", "SYS | Unformatted Student Info"],
         "B2 #128, Students map #2"),
        ("Enrollment Consents Form (link) (Legacy)", "Students",
         ["Enrollment Consents & Acknowledgements", "SYS | Unformatted Prefill URL"], "B2 #129, Students map #3"),
        ("Legacy Student Record ID", "Students", ["ID"], "B2 #130, Students map #221"),
        ("Legacy Unique ID", "Students", ["Unique ID"], "B2 #131, Students map #222"),
        ("Legacy Student #", "Students", ["ST.", "Student Number"], "B2 #132, Students map #216/#217"),
    ],
    "Family Database": [
        ("Legacy Contact ID", "Contacts", ["Contact ID"], "B3 #53 (mirror of Leads 'Legacy Contact ID')"),
    ],
}

# Legacy Lead # decisions (Open Question #4): the smaller number wins (B1 #142); log the other.
LEAD_NUMBER_DECISIONS = {"Arya Hatami": "1881", "McKenna Nichols": "1936", "Owen Singer": "1685",
                         "Lauren Gurch": "1860", "Sergio Olmos": "2546", "Emilio Olmos": "2547"}


def all_source_fields(include_pending=False):
    """{file: {field, …}} used by the legacy note + legacy columns (to check nothing is skipped)."""
    out = {}
    for lines in LEGACY_NOTE.values():
        for _n, _label, file, fields, *_ in lines:
            out.setdefault(file, set()).update(fields)
    for cols in LEGACY_COLUMNS.values():
        for _name, file, fields, _ref in cols:
            out.setdefault(file, set()).update(fields)
    if include_pending:
        for _board, _label, file, fields, _why in PENDING_FINAL_BOARDS_ONLY:
            out.setdefault(file, set()).update(fields)
    return out
