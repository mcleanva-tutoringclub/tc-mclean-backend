# TC McLean: Handoff for Monday Board Build, Data Merging and Migration

> Saved into the project on 24 Nov 2026 from the user's message (Bilal's handoff of 18 Nov 2026).
> Referenced by `claude_Chat_Summary.md` as `claude/Handoff_Monday_Build_and_Migration.md` ("read that first").
> Content below is verbatim.

**Prepared for:** Bilal Raza (Team Lead, Proto)
**State as of:** 18 Nov 2026
**Purpose:** Paste or attach this file in a new Claude chat to continue the TC McLean Ontraport → Monday.com work, mainly data merging, building the Monday boards, and data migration. Read it fully before answering anything.

---

## 0. How to work with Bilal (read first)

**Who writes:**
- The user is Bilal Raza, team lead at Proto.
- Any message or email for this project is written and signed as **Bilal Raza**.
- The client contact is **Michelle Scott (MSS)**, owner/director of Tutoring Club of McLean. Her comments in the sheets are signed "MSS <date>".

**Replies to the client:** keep them soft, simple and non-directive. Don't over-explain. Don't push decisions on her. Ask only about real blockers.

**Reporting changes:**
- Whenever you change a workbook, give Bilal the exact cells you changed (tab + cell or row), because he mirrors every change by hand in his Google Drive copies.
- Don't edit his Field Mapping sheet unless he asks; report what should change instead.

**Yellow flag convention in the Field Mapping sheet:**
- **Light Yellow 1 (hex FFFFD966)** marks a cell that is NOT aligned with the final decision.
- The text itself is left as it is.
- For discarded fields, mark only the **Action** cell.

**Developer documents:**
- Bilal wants developer documents simple, directive and complete. The developer must not have to think, interpret, ask questions or look anywhere else.
- No long explanations; tell him exactly what to do.
- Context for strange fields is fine, but keep it short.

**Two separate processes (must never be mixed):**
1. **Data merging + migration to Monday.** This is what the Developer Guide covers.
2. **Data cleaning.** It is based on the 4 cleaning files sent to the client earlier, and Michelle has NOT approved them yet. Bilal deliberately keeps everything about cleaning out of the developer documents.
- The test migration runs on un-cleaned data.
- Cleaning is done later, as its own step, before the final (LIVE) run.

**Monday has no column grouping:**
- Never mention "grouping of columns" to the client. Monday doesn't offer that, and it confuses her.
- The grey "Category" headings in the Final Boards sheet only organise the sheet.
- Board **groups** (rows grouped by Stage/Status) do exist and are fine to mention.

**Naming:** Michelle uses **"Actual"** for real tests (Ac. = Actual, Pr. = Practice). Never rename it to "Official" anywhere.

**Accuracy:** Bilal is very sensitive to mistakes, because errors "ruin the implementation process". Check facts against the files before stating them. Say where something came from (tab + row + client comment) when he asks "where was it decided?".

**Data sources:** migration values must come from the **Ontraport Excel exports**, never from rules that read values already in Monday items. For example, Leads "Evaluation Type" is computed from the Students export columns, not "derived from the subitems".

---

## 1. Files Bilal will provide in the new chat and what each one is

| # | File | Role | Authority |
|---|---|---|---|
| 1 | `All_Ontraport_Contact_Records_with_ClientApprovedColumnsOnly_afterDuplicatesRemoval.xlsx` | Contacts export (sheet "Contacts"): **2,434 rows, 151 columns** | Raw data |
| 2 | `All_Ontraport_Pipeline_Records_with_ClientApprovedColumnsOnly_afterDuplicatesRemoval.xlsx` | Pipelines export (sheet "Pipeline"): **1,518 rows, 132 columns** | Raw data |
| 3 | `All_Ontraport_Student_Records_with_ClientApprovedColumnsOnly_afterDuplicatesRemoval.xlsx` | Students export (sheet "Students"): **2,377 rows, 460 columns** | Raw data |
| 4 | `All_and_Required_Ontraport_Fields_of_All_Main_Boards_Pipelines_Contacts_and_Students.xlsx` | All Ontraport fields + which are required/approved | Reference |
| 5 | `TC_McLean_Field_Mapping_Leads_Students_Families` (Bilal's Drive version) | Field-by-field mapping with **Michelle's decisions and comments**. Tabs: Read Me · 1. Contacts → Monday · 2. Pipelines → Monday · 3. Students → Monday · 4. New Fields · 5. New Board - Test Scores · 6. New Board - College Planning · DOTHISFIRST!7. Open Questions | **Source of client decisions** |
| 6 | `TC_McLean_Final_Monday_Boards_v3.xlsx` | Client-facing **final board structure**. Tabs: F0 Overview · F1 Leads Pipeline · F1b Leads Subitems · F2 Student Database · F3 Family Database · F4 Test Scores · F5 College Planning · F6 Field Coverage Index | **Final design** |
| 7 | `TC_McLean_Developer_Migration_Guide.xlsx` | Developer instructions (build + migrate) | **Execution document** |

**Alignment rule:**
- Field Mapping (decisions) → Final Monday Boards (final design) → Developer Guide (how to execute).
- All three were checked field by field on 17–18 Nov 2026 and are aligned.
- The 744 approved Ontraport fields map one-to-one between the Field Mapping and Final Boards F6.
- Any future change must be applied to all three, keeping them in sync.

**Counts:** the "October export" counts used everywhere in the Guide (2,434 / 1,518 / 2,377) are exactly these three files.

**Superseded files (ignore if seen):**
- `TC_McLean_Developer_Migration_Runbook.xlsx`, replaced by the Guide.
- `TC_McLean_Final_Monday_Boards.xlsx` and `_v2`, replaced by v3.
- Older mapping versions (`_FINAL_v1…v6`, `_v3`, `_v4`, `_with_Replies`).

**Generator scripts are gone:** the Developer Guide was generated by Python scripts in the old chat's scratchpad, and those scripts are **not** available in the new chat. Future edits must be made directly in the .xlsx, preserving formatting, or by regenerating carefully.

---

## 2. Current status (18 Nov 2026)

Phase 1 milestones:
- Discovery done.
- Field mapping done and client-reviewed.
- Final board design done (v3 + 11/17 update).
- Developer Guide done and aligned.

**Bilal's next step:** hand the Developer Guide + 3 exports + Final Boards to the developer, who builds the 5 boards in a **private TEST workspace** and runs a **test migration** with scripts via the Monday API.

**Confirmed ready for TEST:** yes.

**Still open before LIVE (production) migration:**
1. **Data cleaning.** Michelle must approve the 4 cleaning files; cleaning must be applied before the final run (see section 12).
2. **Fresh exports.** Re-export Contacts, Pipelines and Students in full, adding:
   - Contacts **'Contact Tags'**;
   - Students **'Application 1' … 'Application 10'** (for Admission Type 1–10).

   These are missing from the October export, so leave those columns empty in TEST. Re-run the duplicate removal on the new files. Counts in Guide tab 8 will shift slightly.
3. **Monday users.** People columns only accept active Monday users:
   - Michelle, plus Michael (the new person in Katherine Carroll's former role), need accounts.
   - Success Coaches start as **guests** with their current emails.
   - The user list is tracked in the Users tab of Michelle's "Priorities" sheet.
   - In TEST, People columns stay EMPTY, because Monday notifies people.
4. **Graduation Year.** Final Boards marks it "rule to confirm", so it stays blank until confirmed with Michelle.
5. **Michelle's sign-off** on the test boards (spot-check families she knows) before scheduling LIVE.
6. **Smaller pending inputs (Guide tab 9):**
   - Harrison's school list. Until then: every distinct 'School Name' + 'Other'.
   - Google Drive folder list. Until then: Leads Google Drive column empty.
   - Monday admin access + API token.
   - The tag review. Not blocking: if not done, every tag in use becomes an option.

---

## 3. Target Monday architecture (final)

**5 boards. Exact names:** 'Leads Pipeline', 'Student Database', 'Family Database', 'Test Scores', 'College Planning'.

| Board | 1 item = | Count (Oct export) | Column rows in Final Boards |
|---|---|---|---|
| **Leads Pipeline** (F1 / Guide B1) | 1 FAMILY (primary guardian = one Contacts row). The family's Pipelines are MERGED INTO this item; there is no pipeline board. | 2,434 − 2 Partner + orphan "Family unknown" items | 145 |
| ↳ **Leads subitems** (F1b / B1b) | 1 STUDENT (every Students row, enrolled or not) | 2,377 | 21 |
| **Student Database** (F2 / B2) | 1 student who EVER enrolled (Student Status = Current Student / Past Student / Graduate) | 1,215 (Active 90 · Inactive 940 · Graduate 185) | 142 |
| **Family Database** (F3 / B3) | 1 family with ≥1 Student Database item | ≈900 | 58 |
| **Test Scores** (F4 / B4) | 1 student with any test data | 13 | 178 |
| **College Planning** (F5 / B5) | 1 student with any college data | 46 | 61 |

**Principle:** each fact lives on ONE board; other boards show it with **mirror** columns, so there are no second copies.

**Guardian contact info:** lives on Leads → mirrored to Family Database and Student Database.
- Locked with column permissions on the Student Database (Open Question #13).
- Editable on the Family Database, where edits save back to Leads.

**Family Status:** lives on the **Family Database** (moved 11/17) → mirrored to Leads and Student Database.

**Pre-Enrollment Evaluation columns:**
- The six columns (Evaluation 1/2 Type, Date, Duration) live on the **subitem**. They are mirrored or copied to the Student Database, right before 'Post-Enrollment Evaluations'.
- If Monday can't mirror from the subitem board through the K4 link, the automation layer copies them.
- If Monday blocks K4 entirely, the fallback is Guide tab 9 #6: make normal columns on the Student Database and copy the values.

**Test Scores:**
- 156 score columns (every approved test field minus the 9 ACT Essay columns, which go to the Legacy Note).
- Plus 12 calculated latest/best columns: latest by test date, best by composite, **Actual attempts only**. Kept as number/date columns (not formulas) so they can be mirrored.
- Latest and best SAT/ACT/PSAT + dates are mirrored to the student record.
- Saved views: SAT / ACT / PSAT / All Tests.

**College Planning:**
- College profile; Colleges Applied To ×10 (application + Admission Type + notes); College Offers ×5; Scholarship Offers ×5; 'Additional …' texts.
- Accepted college, major and start year are mirrored to the student record.

**Student Status:** mirrored onto Test Scores and College Planning, for active/inactive filtering.

**Links (Connect Boards). A two-way pair is written from ONE side only:**

| Link | Columns | Match on |
|---|---|---|
| **K1** Family Database ⇄ Leads | FD 'Leads Pipeline' / Leads 'Family Database' | Contact ID |
| **K2** Student Database ⇄ Family Database | SD 'Family Database' / FD 'Students Database' | Student's Contact ID |
| **K3** Student Database → Leads (one-way) | SD 'Leads Pipeline' | Student's Contact ID |
| **K4** Student Database ⇄ Leads subitem | SD 'Leads Student Row' / subitem 'Student Database' | Ontraport student ID |
| **K5** Test Scores ⇄ Student Database | TS 'Student' / SD 'Test Scores' | Student ID |
| **K6** College Planning ⇄ Student Database | CP 'Student' / SD 'College Planning' | Student ID |

For K5 and K6, a student who never enrolled gets no link; log NO_STUDENT_DB.

**Leads Stage / groups, in this order:**
1. Lead
2. Inquiry Call Booked
3. Inquiry Completed
4. Evaluation Scheduled
5. Evaluation Completed – Results Meeting Not Yet Scheduled
6. Results Meeting Scheduled
7. Results Meeting Completed – Decision Pending
8. Onboarding
9. Enrolled
10. Maybe Later
11. Aged Prospect
12. Dead
13. Event Visitor
14. Needs Review (orphans)
15. **Partner** (business/referral partners; starts EMPTY)

**Group sorting:** the Aged Prospect group is sorted by 'Aged Date', newest first.

**Family Status values (Family Database):** Active · Paused · Inactive · Refunded · Do Not Pursue.
- Active if any of the family's students is a Current Student, otherwise Inactive.
- Paused, Refunded and Do Not Pursue are set by staff and never changed by automations.
- Blank for never-enrolled families (the Stage covers them).
- The original Ontraport Family Status goes to the Leads Legacy Note.

**IDs:**
- Account ID `A-000001…`: one per Leads item, ordered by Lead Created Date oldest first; tie → lower Contact ID.
- Student ID `S-000001…`: one per Student Database item, ordered by 'Enrolled' date, else 'First Day', else last; tie → lower Ontraport student ID.
- Never changed once loaded (client 10/25).
- All Ontraport IDs are kept as hidden legacy columns.

**Account settings:** date format **MM/DD/YY** (Michelle 11/5). Column permissions (Pro plan) for the locked mirrors.

**Wording changes:**
- Ontraport "Assessment" → Monday "**Evaluation**".
- "Gameplan / Game Plan Meeting" → "**Results Meeting**".
- Michelle asked for this wording (11/5).

---

## 4. Ontraport export facts (how the data looks)

**Join key:**
- Pipelines and Students have 'Primary Contact' like `3863: Monique Reynolds (mail@x.com) - Added 1666792928`. The number before ':' = Contact ID.
- `0:` = no family. These are **orphans**: 22 students, 25 pipelines.
- Per F0: 2,354 of 2,376 students and 1,182 of 1,204 pipelines link cleanly.

**Column name suffixes:**
- "(2)", "(3)", "(4)" = 2nd guardian / 3rd / 4th contact.
- "Primary Contact …", "Secondary Contact …", "Family …" on Pipelines/Students = **copies** of Contact values. They only fill blanks.
- "PL: …" on Students = a pipeline question stored on the student.
- "(OLD)", "old", "(text)" = older version of the same question; only fills blanks.

**Dates:**
- They come either as real Excel dates or as text 'M-D-YYYY hh:mm AM (EDT)'. Keep the date only; times are US Eastern.
- "(Unix)" twins are NOT migrated. The one exception is Contacts **'Date Added (Unix)'**, the only creation date for contacts; convert it with America/New_York.

**Bulk-import dates** (not real dates for the family):
- Contacts and Students 'Date Added' = **2021-05-10** or **2021-05-17**.
- Pipelines 'Date Added' = **2022-04-07**.

**Values:**
- **0 = blank** in every number field.
- Checkboxes export 'Yes'/'No' ('Y' in 'High Priority'). 'No' also means not answered.
- Multi-choice is comma-separated with no space. Split only on commas **outside brackets**, e.g. "Referral (Teacher, Counselor, Parent, Student, etc.)". 'Desired Start Automation' uses "; ".
- Phones and zips come as numbers. Read them as text; a 4-digit zip gets a leading 0.
- Encoding damage ('â€™', 'ðŸ˜Š') and '_x000D_' line-break codes appear in text.

**Stacked notes:**
- 'All Notes' holds several notes separated by a line of dashes. The developer (Bilal's team) added these separators when creating the export: currently 20 dashes in Contacts, 23 in Pipelines, 15 in Students.
- Bilal's instruction: the developer re-adds the separators himself and must use **one consistent separator in all 3 files** (e.g. exactly 23 dashes).
- 'Note Author', 'Note Created Date' and 'Note Type' are stacked the same way. About 28/53/97 records don't line up; those are posted as one Update.

**Pipelines 'Last Activity'** is almost always empty.

**Glossary:**

| Term | Meaning |
|---|---|
| MCL | Master Client List spreadsheet, pre-Ontraport |
| TCM | Older CRM, pre-Ontraport |
| TLC Meeting | Old meeting type → Legacy Note |
| YTS | Tuition-financing lender, no longer used |
| SSC / Success Coach | All names in the export are former staff → Legacy Note |
| Calendly Booking Details | Old scheduling text → Legacy Note; its date is used for Inquiry Date |
| Pr. / Ac. | Practice / **Actual** test; the number = attempt |

**Field values:**
- **Student Status:** Current Student · Past Student · Graduate (ever enrolled → Student Database) · Lead · Gameplan · Trial or Assessment · Lost (never enrolled → subitem only).
- **Family Status (Ontraport):** Current 82 · Past 537 · Lost 1,087 · Lead 428 · Inquiry 178 · Event Visitor 45 · Partner 2.
- **Student Status counts:** Current 90 · Past 940 · Graduate 185 · Lost 838 · Lead 246 · Gameplan 71 · Trial 7.

---

## 5. Developer Guide: structure and every rule

**Tabs:**
1 START HERE · 2 STEPS (13 steps) · 3 DATA FACTS (understanding only) · 4 COMMON RULES (must follow) · 5 LOAD · B1 Leads · B1b Subitems · B2 Students · B3 Families · B4 Test Scores · B5 College · 6 FIELD MAP · 7 LEGACY & SKIP · 8 OUTPUT & CHECKS · 9 FROM BILAL

**B-tab columns:** # · Monday column · Type · How · Labels · Settings · Source · What to do · What this field is.

**"How" values:**

| How | Meaning |
|---|---|
| COPY | Copy after format rules C1–C11; with several sources, the first non-blank wins |
| MAP | Value → label |
| MERGE | Several sources → one value |
| CALCULATE | Script computes the value |
| GENERATE | New ID |
| LINK | Connect Boards |
| MIRROR / FORMULA | Set up only, never written |
| LEGACY NOTE | Line in the Legacy Note |
| UPDATES | Old notes posted as Updates |
| EMPTY | Create the column, load nothing |

**Rules the developer must never break:**
- Nothing is lost.
- Exact names and order.
- `create_labels_if_missing: false`.
- Scripts only, never hand edits; the run must be repeatable on a new export.
- TEST workspace first.
- TEST is private: no guests, share links, integrations or automations, and no People values.
- Log everything.
- When unsure: log, skip that value, continue, tell Bilal.

**Steps (tab 2):**
1. TEST workspace (MM/DD/YY, token in env var).
2. Create the 5 boards and every column in order (except LINK/MIRROR/FORMULA); B1b columns are subitem columns.
3. Create the LINK columns, then the MIRROR and FORMULA columns.
4. Create groups, hide 'Hidden' columns, read all IDs into a config file (never hardcode IDs).
5. Read the exports as text and check every header from tab 6. A missing header → stop and tell Bilal.
6. Build families via the C7 join; orphans → C19.
7. Build staging tables per board, plus Legacy Notes and Updates.
8. Generate IDs and the Historical Consents file.
9. Load TEST in this order: items → subitems → other boards → links → Updates, writing the crosswalk after every item.
10. Run the tab 8 checks. Fix the SCRIPT, never the data. Rebuild and reload.
11. Send Bilal the results.
12. LIVE run on the final export with the same scripts.
13. Hand over the crosswalk, log, files, scripts and README.

**Common rules C1–C22** (C23 was REMOVED on 17 Nov; see section 8):

| Rule | Topic | Rule text |
|---|---|---|
| C1 | Read as text | Read everything as text, except real Excel dates |
| C2 | Tidy text | Trim; remove `_x000D_`; replace non-breaking spaces; fix mojibake (ftfy or cp1252→utf-8) |
| C3 | Phones | Digits only. 10 digits → +1…; 11 digits starting with 1 → +…; anything else as-is. If Monday rejects it → Legacy Note + INVALID_FORMAT |
| C4 | Dates | → YYYY-MM-DD. A date Monday rejects → Legacy Note + log |
| C5 | Bulk-import dates | Ignore the bulk-import dates where a rule says so |
| C6 | Calendly date | Text after 'Date/Time :' on the first line ('M/D/YYYY' or 'Monthname D, YYYY') |
| C7 | Family join | Family = one Contacts row. The family's pipelines/students = rows with that Contact ID |
| C8 | Family copies | The Contact value wins. Copies fill blanks (Pipelines first, then Students). Both filled and different → keep the Contact value, log CONFLICT |
| C9 | Several pipelines | One Leads item. Latest pipeline = latest 'Date & Time Initiated' (else 'Date Added'); blank there → next latest with a value |
| C10 | Yes/No | Yes/Y → checked. Yes/No status columns copy the labels |
| C11 | Multi-choice | Split outside brackets, trim, map, dedupe |
| C12 | Labels | Case-insensitive match. Some columns say "plus any other value found in the export" / "every distinct value" → create those labels BEFORE the load. Otherwise: blank column + Legacy line '<Ontraport field>: <value>' + UNKNOWN_VALUE |
| C13 | People | Only Monday users. 'Michelle Scott' / 'Michelle' = Michelle; others empty (the name is kept in the '(Legacy)' text column / Legacy Note). TEST: all empty |
| C14 | IDs | See section 3 |
| C15 | Legacy Note | One line per non-blank value, '<Label>: <value>', in tab 7 order |
| C16 | Notes → Updates | See below |
| C17 | STAGE MAP | See below |
| C18 | Partners | The 2 Ontraport contacts with Family Status = 'Partner' (sales-pitch solicitors Charlotte Simons / Love Learning Hub, William Brubaker) are NOT loaded; log EXCLUDED. The new Partner stage stays empty (it's for future real partners) |
| C19 | Orphans | One Leads item 'Family unknown – <student or pipeline name>', Stage = Needs Review; the student goes under it as a subitem; log NO_FAMILY_MATCH |
| C20 | Never-enrolled students | Subitem only. Their Student-Database-type values → the SUBITEM Legacy Note as '<SD column name>: <value>'. Their notes → Updates on the subitem |
| C21 | Old Ontraport links | tutoringclub.pages.ontraport.net links go only into '(Legacy)' columns |
| C22 | Text > ~2,000 chars | First 1,900 chars + ' … (full text in Updates)', plus the FULL text as an Update '[<column> — full text]'. Examples: 96 'PL: Student Concerns / Needs', 2 Students 'Notes' |

**C16 Notes → Updates:**
- Split 'All Notes' plus the Author/Created Date/Type stacks. If the part counts are equal → one Update per note with the header `[10 Jun 2025 · Michelle Scott · Call]` (leave out empty parts).
- If the counts differ → the whole cell as one Update headed '[Ontraport notes]' + NOTES_NOT_SPLIT.
- No duplicate text on the same item (compare ignoring spaces, line breaks and case).
- Post oldest first, so the newest ends on top; undated first.
- **Where to post:** Contacts + Pipelines notes → Leads item. Students notes → Student Database item, or the subitem if never enrolled.
- Never cut text; split as (1/2), (2/2) if rejected.
- The date stamp style in note headers is only for notes. Michelle confirmed this; all date columns are MM/DD/YY.

**NOTES TABLE:**

| # | Source | When to post | Header |
|---|---|---|---|
| 1 | All Notes (all 3 files) | Always | `[date · author · type]` |
| 2 | Contacts MCL Imported Notes | Always (260; none are in All Notes) | `[MCL import]` |
| 3 | Contacts TCM Import Notes | Only if not inside All Notes (4 of 60) | `[TCM import]` |
| 4 | Pipelines TCM Import Notes | Only if not inside All Notes (33 of 64) | `[TCM import]` |
| 5 | Pipelines TCM Import All Notes | Only if not inside All Notes (0 of 24) | `[TCM import]` |
| 6 | Pipelines TCM Last Notes | Only if not inside All Notes nor TCM Import All Notes (0 of 17) | `[TCM import]` |
| 7 | Students TCM Imported Notes | Only if not inside All Notes (1 of 201) | `[TCM import]` |
| 8 | Pipelines/Students Last Note | Only if not inside All Notes (2 of 568 pipelines, 3 of 717 students) | `[Last note]` |
| 9 | Note Date Modified | Never | — |

**C17 STAGE MAP:** rows 1–18 are checked top to bottom and the FIRST match wins; then row 19 always applies.

| Row | If… | Stage = |
|---|---|---|
| 1 | Orphan | Needs Review |
| 2 | Contacts Family Status = Event Visitor | Event Visitor |
| 3 | Latest pipeline Stage = Enrolled, or Status = Closed - Won | Enrolled |
| 4 | Pipeline Stage = Delayed enrollment | Maybe Later |
| 5 | Pipeline Stage = Did not proceed, or Status = Closed - Lost | Dead |
| 6 | Gameplan meeting + Done | Results Meeting Completed – Decision Pending |
| 7 | Gameplan meeting (any other status) | Results Meeting Scheduled |
| 8 | Assessment / Practice test / Trial hour + Done | Evaluation Completed – Results Meeting Not Yet Scheduled |
| 9 | Assessment / Practice test / Trial hour (any other status) | Evaluation Scheduled, BUT 'Evaluation Completed – Results Meeting Not Yet Scheduled' if the family's evaluation date (earliest Students 'Assessment 1', or 'Assessment 1 old') is before migration day |
| 10 | Inquiry Qualified | Inquiry Completed |
| 11 | Lead call (Booked In) | Inquiry Call Booked |
| 12 | Inbound lead (Not booked) | Lead |
| 13 | No pipeline stage | Contacts Pipeline Stage/Status, same rows as above |
| 14 | Still nothing: Contacts Sales Stage = Qualified Lead / New Prospect / Closed - Won | Inquiry Completed / Lead / Enrolled |
| 15 | Any student Current/Past/Graduate, or Family Status Current/Past | Enrolled |
| 16 | Family Status Lost | Dead |
| 17 | Family Status Inquiry | Inquiry Completed |
| 18 | Family Status Lead or blank | Lead |
| 19 | **LAST CHECK:** the stage found is an active one (Lead through Results Meeting Completed – Decision Pending) AND the family's LAST ACTIVITY DATE is > 60 days before the run day | **Aged Prospect**; write that date into 'Aged Date' |

Row 19 definitions:
- **Last activity date** = the latest of:
  - Contacts 'Last Activity';
  - 'Last Activity' of the family's pipelines and students;
  - the pipelines' 'Date & Time Initiated' and 'Date Added' (ignore 4-7-2022);
  - every 'Note Created Date'.
- If none of those exist → Contacts 'Date Added (Unix)'.
- Result: about **625 of 631** families in the October data, run in Nov 2026.

After the stage map, always write the Legacy line 'Pipeline (Ontraport): <Stage> / <Status>' for every pipeline.

**Key column-level rules (all aligned with Final Boards):**
- **Evaluation Type** (Leads, multi-select: Assessment; Practice Test; Trial Hour):
  - Computed from the Students export 'Assessment 1 Type' / 'Assessment 2 Type' of the family's students.
  - Full / Partial* → Assessment; Trial Session → Trial Hour; Practice SAT / ACT / … → Practice Test.
  - Taken from the export, NOT from Monday subitems.
- **Evaluation Date(s)** (Leads):
  - A normal Date column (How = CALCULATE in the Guide, 'Merged' in Final Boards F1 row 24): the earliest Students 'Assessment 1' (else 'Assessment 1 old') among the family's students, filled at migration from the export.
  - After go-live it is set when the family's first evaluation is booked.
  - Only Evaluation 1 is used, here and in the stage-map check. It feeds the 'Days: Inquiry → Evaluation' formula.
- **Enrolled Date:** the Closed-Won date ('Date & Time Completed' of the latest Closed - Won pipeline) first; else the earliest student 'Enrolled'.
- **Dead Date:**
  1. 'Date & Time Completed' of the latest Closed - Lost pipeline.
  2. Else Students 'Did Not Enroll' (3 records), plus the Legacy line 'Did Not Enroll: <date>'.
- **Inquiry Date:** includes the Calendly booking date (C6). The full Calendly text goes to the Legacy Note.
- **Enrolled Students** (Leads): recounted at migration from the connected Student Database records. Michelle 10/22: "yes, please recompute!"
- **Weblead Student(s) / Grade Level(s) / School(s) / Student Notes:**
  - Copied as typed from Pipelines 'Web Inquiry - …', from the latest pipeline that has one.
  - Student Notes: HTML tags removed.
  - Some records have addresses typed in the wrong field; migrate them as-is.
- **Labels made explicit in the Guide:**
  - 32 package labels, including "Prepay Summer Only (36 hours)".
  - Frequency labels 1–10 and 1–6.
  - "plus any other value found in the export" for RDNP (Reason Did Not Proceed) and for Reason Student Left.
  - Reason Left 2–7 are multi-select with the same labels.
- **Photo Permission** (per student, on the Student Database; 3 options):
  - Students with all 3 Ontraport photo boxes = 'Yes' → loaded as "**Don't use photo**" and listed in photo_review.xlsx (82 expected).
  - If two boxes are ticked → the safest option.
- **Best Time to Call:** parse morning/afternoon/evening/night words. If none are found → Legacy line 'Best Time to Call (Ontraport): <text>'.
- **Preferred Start Date** (Pipelines) → Legacy Note (17 records).
- **Katherine Carroll** (former employee): records where she was Director (777) or Inquiry Owner (171) keep her name in the hidden '(Legacy)' text columns ("Director (Legacy)", "Inquiry Owner (Legacy)"). The People column holds Michelle (740) and later Michael.
- **Other Staff Attending:** a People column for information. Non-users (today: Amber) → Legacy line. 'Who attended?' (2 answers) → Meeting Notes.
- **Contact Tags:**
  - Enrolled families → Family Database column.
  - Never-enrolled families → Leads Legacy line.
  - Pipeline Tags on Leads; Student Tags on the Student Database.
- **Success Coach:** assigned per family; lives on the Family Database and is shown on each student. The old Ontraport SSC/Academic Coach names (all former staff) → Student Database Legacy Note.
- **School District:** not asked on forms; filled automatically from the School chosen (later automation).
- **Next Touch:** starts with the St. Johns option list. Next Steps Date sits next to it.
- **Source Review:** 103 families whose source is a sibling/previous-client option; those two options are retired after the review (post-migration view).
- **Historical_Consents.xlsx:**
  - The 15 Ontraport consent checkboxes plus signer and dates, one row per FAMILY.
  - If siblings differ → use the student with the latest 'Date Enrollment Consents & Acknowledgements Submitted' and log CONFLICT.
  - The new acknowledgements JotForm replaces them going forward.

**Tab 5 LOAD (Monday API):**
- GraphQL at `https://api.monday.com/v2`; header Authorization; the same API-Version on every call.
- **Load order:**
  - L1 Leads items (group = Stage)
  - L2 Subitems
  - L3 Student Database (group = Status)
  - L4 Family Database (group = Family Status)
  - L5 Test Scores / College Planning
  - L6 Links (`change_multiple_column_values`)
  - L7 Updates (`create_update`; body is HTML, line break → `<br>`)

**Value formats:**

| Type | Format |
|---|---|
| text | `"…"` |
| long_text | `{"text":…}` |
| numbers | `"123.5"` |
| status | `{"label":…}` |
| dropdown | `{"labels":[…]}` |
| date | `{"date":"YYYY-MM-DD"}` |
| email | `{"email","text"}` |
| phone | `{"phone":"+1…","countryShortName":"US"}` |
| checkbox | `{"checked":"true"}` |
| link | `{"url","text"}` |
| people | `{"personsAndTeams":[{"id","kind":"person"}]}` |
| board_relation | `{"item_ids":[…]}` |
| mirror / formula | Never written |
| blank | Omit the column |

**Limits (Pro plan):** 10,000 calls/day (reset at midnight UTC) · 2,500 requests/min · 100 concurrent · 10M complexity/min.
- Batch about 25 mutations per request with aliases.
- On limit errors, wait retry_in_seconds and retry.
- Other errors → API_ERROR, continue.
- Resume via the crosswalk; every step is idempotent.

**Tab 7 LEGACY & SKIP.** These are the Guide's numbers. The Final Boards F1 legacy list is numbered differently; for example, Next Steps Duration is line #14 at F1 row 179 (row 182 before the 11/18 row deletion).

*Leads 'Legacy Note (Family)', 18 lines:*
1. Family Status (Ontraport)
2. Pipeline (Ontraport) <Stage>/<Status> per pipeline
3. Title, only when Occupation is filled; otherwise Title → Primary Occupation
4. Title (2)
5. Preferred Communication (1/2)
6. Team Assist
7. Calendly Booking Details, full text per pipeline
8. Other Staff Attending (non-users)
9. TCM Entry #
10. Next Steps Duration (Pipelines + PL: Students)
11. Date Modified (Ontraport)
12. Pipeline Date Modified (latest pipeline)
13. Student Full Name (Ontraport)
14. Contact Tags, families without a Family Database item only
15. Preferred Start Date
16. Did Not Enroll, only when used for Dead Date
17. Best Time to Call (Ontraport), only when no time word is found
18. Unknown label / rejected phone or date

*Subitem 'Legacy Note (Student)':*
1. First TLC Meeting (+ duration)
2. Student Database values of never-enrolled students (C20)
3. Unknown labels

*Student Database 'Legacy Note (Student)':*
1. First TLC Meeting
2. Success Coach (former)
3. Program / Subject
4. Program Start Date
5. Student Identifier (Ontraport)
6. Date Modified
7. Date Added
8. Date Student Added
9. Student Tags (only tags removed in Michelle's review; none today)
10. ACT Essay (actual, attempt n), scores above 0
11. ACT Essay (practice, attempt n), scores above 0
12. Unknown labels

*NOT MIGRATED (49 columns):*
- **Unix twins.**
- **Always-empty columns:** Fax, Fax (2), Imported Marketing Source, Family Imported Marketing Source, Start/End Date 8–10, Reason Left 8–10, Assessment 3/4 (+Type, +old), Date of Review, the "who was missing" heading.
- **Constants:** Deceased = No; New Pipeline = No.
- **System fields:** Automations, Link with pipeline, Student Pipeline relationship ID, Owner (Students), '!Test for ticket 656999', TCM Lead Number (1 record).
- **Unique ID** (Pipelines): crosswalk only.

**Tab 8 OUTPUT & CHECKS:**
- **Files:**
  - crosswalk.csv
  - migration_log.csv (issue types: EXCLUDED, CONFLICT, UNKNOWN_VALUE, INVALID_FORMAT, NO_FAMILY_MATCH, NO_STUDENT_DB, NOT_A_USER, NOTES_NOT_SPLIT, API_ERROR)
  - Historical_Consents.xlsx
  - photo_review.xlsx (82)
  - needs_review.xlsx
  - deceased_check.xlsx (secondary guardians marked deceased; 7 to confirm)
- **16 checks:**
  - crosswalk totals = file rows; EXCLUDED = 2 Partners only;
  - Leads items = 2,434 − 2 + orphans;
  - subitems = 2,377;
  - Student Database = 1,215;
  - Family Database = families with ≥1 Student Database item;
  - Test Scores 13 / College Planning 46;
  - Aged ≈625 and no stale active families;
  - links 100%;
  - mirrors visible;
  - 0 new labels;
  - phones +1 or logged;
  - photo 82;
  - Updates posted = prepared;
  - IDs unique, in order;
  - TEST privacy;
  - 20-record spot check per board.

---

## 6. Decision log (what was decided, when, and where)

| Decision | Source |
|---|---|
| **Family Status lives on the Family Database** (drives its groups); mirrored to Leads and Student Database | Bilal 11/17. Matches Open Questions C14 (original plan). Rule from Open Question #2 (meeting 10/22): Student Status is the source of truth; 'Do Not Pursue' added (client 10/31) |
| **Partner stage** added to Leads (empty, for future business/referral partners; no Account ID, no Family Database item, excluded from sales views/reports/Mailchimp sync). The 2 Ontraport 'Partner' contacts stay EXCLUDED | Bilal 11/17. Exclusion: Open Questions row 8, MSS 10/22 "fine to exclude them"; Proto reply: they stay in the backup; a Service Partners & Referrals board is a future request |
| **Aged Prospect at migration** = any family landing in an active stage with no activity for > 60 days, applied to everyone (not only Katherine's 2023 leads). **No FYI to Michelle** | Threshold: Michelle 11/5 "60 days, please". Generalisation: Bilal 11/17 ("we don't have to confuse Michelle with past leads in active stages") |
| Katherine Carroll's 180 Pending 2023 pipelines → Aged Prospect (covered by the 60-day rule) | Client 10/31 (Pipelines tab row 2 thread) |
| **Next Steps Duration** (Pipelines 'Duration of Next Steps Meeting' + Students 'PL: Duration of Next Steps Meeting') → **Legacy Note**, not a column | Pipelines row 60, MSS 10/25 "Merge into Legacy Note… Don't think we now need this". Students row 198, MSS 10/25 "Merge Confirmed - covered in pipeline comments" |
| Evaluation durations kept as **columns** (not Legacy) | Students rows 153/157; proceeding unless Michelle prefers Legacy |
| Photo Permission per student on the Student Database + a per-student photo-consent JotForm | Michelle 11/5 |
| Success Coach per family (Family Database), shown on students | 11/13 version |
| Tags split into Pipeline Tags (Leads), Contact Tags (Family Database), Student Tags (Student Database) | 11/13 version |
| 'Inquiry Taker' renamed back to 'Form Fill Initials' | 11/13 version |
| Latest/best SAT/ACT/PSAT + dates and accepted college/major/start year mirrored to the student | Michelle 11/5 |
| Latest/best count **Actual** tests only | Assumption stated in F0; not objected to |
| Date format MM/DD/YY; note headers keep the "DD Mon YYYY" stamp | Michelle 11/5 |
| Enrolled Students recomputed | Michelle 10/22 (Contacts row 138) |
| Account/Student IDs oldest → newest, never changed | Client 10/25 |
| Work Phone Ext kept as **separate columns** (Primary/Secondary Work Phone Ext), even though Contacts L32/L58 say discard/merge | Final Boards decision; Field Mapping cells flagged yellow |
| Pipelines 'Calendly Booking Details' → Inquiry Date + Legacy Note; 'Last Note' → Updates; Students 'Last Note' → Updates; Students 'Family Imported Marketing Source' → not migrated (0 records) | Final Boards; flagged yellow in Field Mapping |
| Monday has no column grouping; never mention it to the client | Bilal |
| "Actual" not "Official" | Bilal / Michelle's wording |
| Cleaning fully separate from migration; nothing about cleaning in developer docs | Bilal |
| Migration values come from the Ontraport exports, not from Monday items | Bilal |
| **C23 removed:** NO subitems created from Web Inquiry data for families with no Students row. Those 346 families get a Leads item with no subitems; their typed children info stays in the Weblead columns | Bilal 11/17 |
| Note separators: the developer re-adds them consistently | Bilal |
| **No student summary columns on Leads:** Student(s) Name, Student Stage(s) and Grade(s) were REMOVED from the Leads board; the family's students are seen in its subitems (and on the Family Database for enrolled families). No mirrors or automations for them (client never asked for them on Leads; New Fields row 8 asked for names/grades/status on the **Family** Database, which keeps them) | Bilal 11/18 |
| **Evaluation Date(s) kept on Leads** as a normal Date column (not a mirror), filled at migration from Students 'Assessment 1' (else 'Assessment 1 old'), because the client-approved 'Days: Inquiry → Evaluation' formula needs it (New Fields row 7, MSS 10/25 "love it") | Bilal 11/18 |
| Developer method: scripts via the Monday API; Ontraport data = Excel files only | Bilal (answers to setup questions) |

---

## 7. Field Mapping sheet: the 13 cells marked Light Yellow 1 (not aligned with the final decision)

Bilal has applied these in his Drive copy. The text is unchanged; the fill only signals misalignment.

| Tab | Cell | Says | Final |
|---|---|---|---|
| 1. Contacts | D3 | Leads Pipeline + Family Database | Family Status lives on the Family Database (mirror on Leads) |
| 1. Contacts | I3 | Current→Active; Past→Inactive; …; Partner→flag | Active if any student is Current, else Inactive; staff set Paused/Refunded/Do Not Pursue; Partners excluded |
| 1. Contacts | L32 | Discard: merge extension into Phone Number | Separate 'Primary Work Phone Ext' column |
| 1. Contacts | L58 | Discard: merge extension into Phone Number | Separate 'Secondary Work Phone Ext' column (E58 was already yellow) |
| 1. Contacts | I143 | Closed-Won→Enrolled, Closed-Lost→Dead/Aged | Closed-Lost → Dead only (Aged applies only to active stages) |
| 2. Pipelines | E8 | Calendly Booking Details (Legacy) | Inquiry Date + Legacy Note |
| 2. Pipelines | E60 | Next Steps Duration | Legacy Note |
| 2. Pipelines | E128 | Last Note (Family) | Updates |
| 3. Students | F99 | Merge with another field | Not migrated, 0 records (Action cell only) |
| 3. Students | E198 | (→ Next Steps Duration) | Legacy Note (F198 already yellow) |
| 3. Students | E239 | Last Note (Student) | Updates (F239 already yellow) |
| 4. New Fields | C4 | Old stage list (Contacted, Review Completed, Enrolled & Active Family…) | Final stage list including Partner |
| 4. New Fields | E6 | Aged-prospect automation (auto-move after 30 days) | 60 days |

**Cells that were already yellow and still apply:**
- Contacts H3 (Family Status options).
- Pipelines H12/I12 (stage list/mapping, already includes Partner) and E13/F13.
- Students E150/E154 (Assessment 1/2 Type naming → Evaluation 1/2 Type).

**Already aligned, no flag needed:**
- Pipelines row 13 (Closed-Lost→Dead).
- Students row 190 (Did Not Enroll → Dead Date + note).
- Pipelines row 47 (Weblead Student(s) copy).

---

## 8. Change logs from the final sessions

**Final Monday Boards v3, the 11/17 update** (Bilal mirrored these in Drive):

*Family Status move:*
- F1 row 7 (D–K) is now a **mirror** (purple fill): "Mirror (from Family Database)".
- F3 row 7 (D–K) is a real Status column (fill removed); I7 = "Main · mirrored to F1, F2".
- F2 row 26 (D, G, K) is the Student Database mirror.
- Count lines F1 D200 (now D197) and F3 D45; F6 D5, G5, G306; F0 B31.

*Partner stage:* F1 E10, H10, K10, D201, D205.

*Aged rule:* F1 H10, K10, G29, H29, K29, D205.

*F0 Overview:* new section "UPDATE 11/17" (rows 90–93: Family Status, Partner stage, Aged prospects at migration).

*Alignment fixes:*
- F1 **row 182** (now row 179 after the 11/18 deletion) is the new Legacy Note line #14: "Duration of Next Steps Meeting (Pipelines); PL: Duration of Next Steps Meeting (Students) — client 10/25: merge into Legacy Note", example "Next Steps Duration: 30 minutes". Merges A:C, D:H, I:K.
- F1b **row 32** cleared (the duplicate subitem line).
- F6 column D, **rows 214 and 484** → "Leads Pipeline".

**Developer Guide (final version, after C23 removal):**
- Evaluation Date(s) uses Evaluation 1 only, and the stage-map row 9 check uses the same.
- Enrolled Date order: Closed-Won first, then the earliest Enrolled.
- Dead Date order: Closed-Lost, then Did Not Enroll + legacy line.
- Explicit package (32) and frequency labels; "plus any other value" for RDNP and Reason Left.
- Tab 7 gained the Student Tags and Did Not Enroll lines.
- Evaluation Type and every other column source rewritten to come from export columns.
- Aged rule generalised (row 19); Katherine-specific conditions removed.
- Partner handling: C18 + an empty Partner group.
- Separator wording: the developer adds the dash lines himself, consistently.
- **C23 removed everywhere:**
  - the rule row;
  - step 6 text;
  - the B1 Weblead Student(s) note;
  - the B1b Subitem Name note;
  - the `weblead_subitems.xlsx` output;
  - the subitem check is now just 2,377.

  A search of the final Guide finds no C23 or weblead_subitems references.

**Final Monday Boards v3, the 11/18 update:**
- F1 row 24 (Evaluation Date(s)): now D 'Date', F 'Merged', G 'Assessment 1; Assessment 1 old (Students)', H new rule text, I 'Main', K change note; fill changed from purple (mirror) to the Merged colour.
- F1 E32 (Days: Inquiry → Evaluation): 'Evaluation Date(s) − Inquiry Date'.
- F1 rows 163–165 (Student(s) Name, Student Stage(s), Grade(s)) DELETED. Everything below moved up 3 rows: the Legacy Note section now starts at row 164; the Next Steps Duration legacy line is now **row 179** (was 182); the counts line is now **D197** (was D200): '145 column rows … Merged 30 … Mirror (view-only) 1'; the board notes are now rows 198–205.
- F0 B28: '148 column rows' → '145 column rows'.
- F0 rows 95–96: new 'UPDATE 11/18' section ('Students on the family row').
- Field Mapping: no change needed.
- Developer Guide: B1 now has 145 rows (the 3 columns removed); Evaluation Date(s) How = CALCULATE; the 'SUMMARY' How type no longer exists (removed from tab 1 and from L1 in tab 5).

---

## 9. Intentional differences between Final Boards and the Guide

These are all cleaning items. Final Boards (F0 "Global migration rules") mentions them, but the Guide deliberately leaves them out because cleaning is a separate process:
- Test/training records (e.g. Growth Studios 'Ritch Test'), empty or bot web leads, duplicate households (merged first).
- Splitting URL-encoded names.
- Clearing form-prefill tokens [add2], [zip], [lastname2], [sms2].
- 39 wrong '+61' phone prefixes.
- Philippines test records.
- 13 contacts with dropdown IDs from the wrong list.
- 26 students with shifted Grade/School/District rows.
- Emails trimmed/lower-cased.
- Naumoff / Johnson unticked items.

F0 also mentions reading dropdown labels from Ontraport field metadata (API). The developer works from **Excel exports only**, where the values are labels.

**The cleaning process must cover all of these before the LIVE run. In TEST they will appear as-is.**

---

## 10. Detail that exists only in the Guide (not contradicting Final Boards)

- Photo permission when two boxes are ticked → the safest option.
- Best Time to Call word parsing + its Legacy fallback.
- Graduation Year not derived in either file ("rule to confirm").

---

## 11. Known technical caveats for the build

**K4 (Student Database ⇄ subitem):** Monday may not allow a Connect Boards column to the subitems board. Fallback (Guide tab 9 #6):
- Skip 'Leads Student Row'.
- Make the 6 Pre-Enrollment Evaluation columns + 'Preferred Location' normal columns on the Student Database and copy their values.
- Tell Bilal.

**Mirrors from subitems:** if a mirror through K4 doesn't work, the automation layer copies the values (read-only column, updated when the subitem changes).

**People columns:** must be EMPTY in TEST, because Monday notifies people.

**Labels:** `create_labels_if_missing: false`. Pre-create labels only where the column says "plus any other value"/"every distinct value". Schools: every distinct School Name + 'Other' until Harrison's list arrives.

**Mailchimp:** Partners are excluded from the family sync.
- Separate Mailchimp sync work exists in the project docs: `claude/MailChimp_Sync_v2_After_Michelle_Meeting.md`, `claude/MailChimp_Tagging_and_Sending_Model.md`, `claude/MailChimp_List_Sync_Requirements_and_Workflow.md`.
- It is not part of this migration.

**Automations are NOT part of the migration job.** The automation audit lives in project docs:
- `claude/Make_Scenario_Analysis_97.md`
- `claude/Ontraport_Automation_Audit_v2_Index.md`
- `claude/C18_Logging_and_Error_Handling_Implementation.md`

**Post-migration deliverables (Proto):**
- Source Review view (103 families).
- Photo consent follow-up list (82).
- Deceased-guardian check (7).
- Needs Review list.
- Unmatched Google Drive folders.
- Per-board totals.

**Later phases** (noted, not built): test-prep consolidation/superscoring, college reporting, hours tracking, goal alerts, Service Partners & Referrals board, an evaluations list. Hours/payments columns on the Family Database come in Phase 2.

---

## 12. Suggested first moves in the new chat

1. Load the 7 files. Confirm the export row counts (2,434 / 1,518 / 2,377) and that the Guide has no 'C23'.
2. If the developer asks questions, answer from the Guide first, then Final Boards, then the Field Mapping (client decision + comments). Quote the tab/row.
3. For any change, update **all three** documents consistently. Report exact cells to Bilal. Never touch his Field Mapping unless asked: flag with Light Yellow 1 instead.
4. Keep cleaning topics out of developer-facing material unless Bilal starts the cleaning process.
5. When the test load is done, help review the developer's tab 8 check results and the migration log. Then prepare a short, soft summary for Michelle (signed Bilal Raza) asking her to spot-check a few families.
