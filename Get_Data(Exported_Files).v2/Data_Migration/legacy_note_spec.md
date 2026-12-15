# Legacy Note specification + Not migrated fields

Guide tab 7 (LEGACY & SKIP) is not in the project. The same client decisions are in the
**LEGACY NOTE** and **NOT MIGRATED** sections at the bottom of each Final Monday Boards tab
(`migrationCriteria/TC_McLean_Final_Monday_Boards/F1…F5`). They are copied here exactly, with the
guide rows that add Legacy Note lines.

Format (guide C15): one line per **non-blank** value, `<Label>: <value>`, in the order below,
separated by line breaks. Blank values are skipped.

> **Update 24 Nov:** the guide's real tab 7 is quoted in `migrationCriteria/Handoff_Monday_Build_and_Migration.md` §5.
> It is authoritative: Leads 18 lines, Subitem 3, Student Database 12, in that order. `core/legacy_spec.py` follows it.
> Compared with the F-tab tables below, it ADDS: Pipeline Date Modified (latest pipeline only), First TLC Meeting on
> the Student Database too, and ACT Essay for all actual attempts 1–3 + practice 1–6 (scores above 0).
> Three lines are only in the F tabs (Contacts' own Pipeline Stage/Status, Pipeline Tags, Reason Student Left);
> they are kept as PENDING, not written until Bilal confirms.

**Machine-readable version used by the scripts: `core/legacy_spec.py`.** It has the Legacy Note lines
(label, source file, field(s), condition, where decided) and the hidden Legacy columns. Verified 24 Nov:
every source field exists in our Step 3 data, every F6 'Legacy' field is covered, and every legacy column exists in the models.

## By source file (where each Ontraport field's legacy value goes)
| Source | Legacy Note line(s) → board | Hidden Legacy column(s) |
|---|---|---|
| **Contacts** | Leads: Family Status (Ontraport) · Pipeline (Ontraport) [Contacts' own stage/status] · Title (if Occupation filled) · Title (2) · Preferred Communication · Preferred Communication (2) · Date Modified (Ontraport) · Student Full Name (Ontraport) · Contact Tags (Ontraport) [never-enrolled families / tags not kept] | Leads: Legacy Contact ID · Legacy Unique ID · Family Info Form (Prefill) (Legacy) · Family DB: Legacy Contact ID (mirror) |
| **Pipelines** | Leads: Pipeline (Ontraport) [per pipeline] · Team Assist · Calendly Booking Details · Other Staff Attending [non-users] · TCM Entry # · Date Modified (Ontraport) · Pipeline Tags (Ontraport) [tags not kept] · Next Steps Duration · Best Time to Call (Ontraport) [unrecognised] · Preferred Start Date | Leads: Legacy Pipeline ID(s) · Director (Legacy) · Inquiry Owner (Legacy) · Meeting Lead (Legacy) |
| **Students** | Leads: TCM Entry # · Next Steps Duration (PL:) · Did Not Enroll [when it gives Dead Date] · Subitem: First TLC Meeting · C20 values of never-enrolled students · Student DB: Success Coach (former) · Program / Subject · Program Start Date · Student Identifier (Ontraport) · Date Added / Date Modified / Date Student Added (Ontraport) · Reason Student Left [if merge rejected] · Student Tags (Ontraport) [tags not kept] · ACT Essay (actual, attempt 1) | Leads: Legacy Lead # · Legacy Prospect # · Guardian Info & Emergency Release Form (link) (Legacy) · Student DB: Legacy Student Record ID · Legacy Unique ID · Legacy Student # · Student Info Form (link) (Legacy) · Enrollment Consents Form (link) (Legacy) |

## Leads Pipeline → 'Legacy Note (Family)' (B1 #136)
| # | Ontraport field(s) → Legacy Note | Written as (example) |
|---|---|---|
| 1 | Family Status (Contacts), the original Ontraport value (also B3 #3) | `Family Status (Ontraport): Lost` |
| 2 | Pipeline Stage + Pipeline Status (Pipelines & Contacts), original values, one line per pipeline (C17) | `Pipeline (Ontraport): Gameplan meeting / Pending` |
| 3 | Title (Contacts), only when Occupation already had a value (B1 #49) | `Title: Mrs.` |
| 4 | Title (2) (Contacts) (B1 #70) | `Title (2): Father` |
| 5 | Preferred Communication (Contacts); Preferred Communication (2) (Contacts) | `Preferred Communication: Email` |
| 6 | Team Assist (Pipelines) | `Team Assist: Katherine Carroll` |
| 7 | Calendly Booking Details (Pipelines), full text; its date is also used for Inquiry Date (C6) | `Calendly Booking Details: Event: Inquiry Call / Date/Time: … / Phone: …` |
| 8 | Who else attended / visited? (Pipelines): names that are not Monday users (B1 #108) | `Other Staff Attending: Amber` |
| 9 | TCM Entry Number (Pipelines); TCM Entry Number (Students), same series | `TCM Entry #: 185` |
| 10 | Date Modified (Contacts); Date Modified (Pipelines) | `Date Modified (Ontraport): 2024-03-14` |
| 11 | Student Full Name (Contacts) | `Student Full Name (Ontraport): Smith` |
| 12 | Pipeline Tags not kept after Michelle's review; Contact Tags of contacts that never enrolled (no Family Database item) and tags not kept | `Pipeline Tags (Ontraport): …` · `Contact Tags (Ontraport): …` |
| 13 | Deceased (3) / Deceased (4) and any 3rd/4th-contact value not written to 'Other Family Members' (none expected) | — |
| 14 | Duration of Next Steps Meeting (Pipelines); PL: Duration of Next Steps Meeting (Students) | `Next Steps Duration: 30 minutes` |

Lines added by the guide's column rules (same Legacy Note):
- B1 #22 Dead Date from Students 'Did Not Enroll' → `Did Not Enroll: <date>`
- B1 #97 Best Time to Call not recognised → `Best Time to Call (Ontraport): <text>`
- B1b #10 Pipelines 'Preferred Start Date' (a date, not a label) → family Legacy Note
- C3 phone rejected → `<column name>: <value>` · C4 date rejected → Legacy Note · C12 unknown label → `<Ontraport field name>: <value>`

## Subitems → 'Legacy Note (Student)' (B1b #20)
| # | Ontraport field(s) | Written as (example) |
|---|---|---|
| 1 | First TLC Meeting; First TLC Meeting Duration; First TLC Meeting Duration (text) (Students) | `First TLC Meeting: 2019-03-04 (45 minutes)` |
Plus C20: for never-enrolled students, every value that belongs to a Student Database column →
`<Student Database column name>: <value>` (e.g. `Allergies: peanuts`). C12 unknown labels as above.

## Student Database → 'Legacy Note (Student)' (B2 #127)
| # | Ontraport field(s) | Written as (example) |
|---|---|---|
| 1 | Student Success Coach / Academic Coach (Students), names of former staff | `Success Coach (former): Grace T` |
| 2 | Program / Subject; Program Start Date (Students) | `Program / Subject: Reading` · `Program Start Date: 2018-09-10` |
| 3 | Student Identifier (Students) | `Student Identifier (Ontraport): Alex_jane@email.com` |
| 4 | Date Modified; Date Added (raw bulk-import value); Date Student Added (Students) | `Date Added (Ontraport): 2021-05-04` |
| 5 | Reason Student Left, only if Harrison rejects a proposed merge for one of the 12 students | `Reason Student Left: Slow progress` |
| 6 | Student Tags values Michelle does NOT keep as options | `Student Tags (Ontraport): import-2022-04, …` |
| 7 | Essay - Ac.ACT 1 (Students, 2 scores); the 9 ACT Essay fields are not columns | `ACT Essay (actual, attempt 1): 8` |

## Family Database, Test Scores, College Planning
No Legacy Note column (F3: the family's Legacy Note lives on the Leads item; F4: the ACT Essay
scores go to the Student's Legacy Note; F5: none).

## Not migrated (no column; values stay in the Ontraport backup + crosswalk)
**Leads (F1):**
- Fax, Fax (2) (0 records)
- Deceased (Contacts) (constant 'No')
- all '(Unix)' twins
- Imported Marketing Source / Family Imported Marketing Source (0 records)
- "If applicable, who was missing? (Check all that apply):" (0 records)
- Automations (Pipelines, Students)
- Unique ID (Pipelines) (crosswalk only)
- Primary Contact (Pipelines), the join key
- Web Inquiry - Best time to call (old), after merging its 1 record
- the 2 Partner contacts
- test / training / spam / empty records (per the cleanup lists)
- TCM Lead Number (Pipelines, 1 record)

**Subitems (F1b):**
- Assessment 1–4 (Unix), First TLC Meeting (Unix)
- Assessment 3 / 4 fields (0 records)
- Link with pipeline; Student Pipeline relationship ID

**Student Database (F2):**
- the 15 consent/policy checkboxes + signer + dates + Signed A and C. These go to **Historical_Consents.xlsx** (16 fields; `core/field_map.consents_fields()`).
- Start / End Date and Reason Left 8–10 (always empty)
- Owner (Students)
- New Pipeline
- !Test for ticket 656999
- Automations
- '(Unix)' twins
- Date of Review (Students)
- all per-student copies of family values (merged into Leads, mirrored here)

The full field-by-field list (all 744 approved fields with treatment) is F6, read by `core/field_map.py`.
