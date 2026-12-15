# Migrated items — Ontraport → Monday (TEST)

Generated 12/11/2026 20:12 by `Data_Migration/tools/migrated_items_report.py`. Item IDs link to the item in Monday. Run logs: [MIGRATED_ITEMS_LOGS.md](MIGRATED_ITEMS_LOGS.md).

## Status

This file has two separate parts:

- **PART A — NEW items:** the 16 data-mismatch / rule-breaking cases from Bilal's list (`TC_McLean_TEST_Records_for_Developer.xlsx`, 10 Dec 2026) — the items you asked to migrate.
- **PART B — PREVIOUS items:** the earlier test loads (09–10 Dec: 10-family test + rule-coverage sample). Not part of the 16 cases.

- **NEW:** 14 test records → 38 Monday items · **38 / 38 loaded and matched** column by column (each record loaded and read back on its own).
- **Case checks:** **67 PASS · 0 FAIL** (last checked 2026-12-10 22:01:40). Cases 15–16 are checked offline — their record (900124) is only in `TC_McLean_TEST_Records_for_Developer.xlsx`.
- **PREVIOUS:** 449 items from the earlier loads (Part B). All test items (new and previous) are deleted before the real migration (`migrate.py --reset --yes`).
- Cases 3 and 8 are the same family (Mike Kane, Contact 3807): its 2 items are counted once.

| Board | NEW (16 cases) | PREVIOUS loads | All items on the board |
|---|---|---|---|
| Leads Pipeline | 13 | 122 | 135 |
| Leads Pipeline — Subitems | 13 | 167 | 180 |
| Student Database | 6 | 89 | 95 |
| Family Database | 4 | 59 | 63 |
| Test Scores | 1 | 5 | 6 |
| College Planning | 1 | 7 | 8 |
| **Total** | **38** | **449** | **487** |

## Errors and what to do

Errors = rows of `output/migration_log.csv` written by each item's own load, plus the column-schema check (`tools/schema_check.py`, schema files in `.claude/schema/`). No item was skipped: every bad value is blank in its column, kept in the item's Legacy Note and logged (rules C12 / C25).

| Error type | NEW items | PREVIOUS items | Meaning | What to do |
|---|---|---|---|---|
| COLUMN_MISMATCH (schema check) | 14 | 2 | a cell holds another column's value (shifted columns) | correct School / Grade / District in Monday later — see Part C |
| CONFLICT | 0 | 15 | two exports disagree | Contacts value kept (C7) — check if wrong |
| INVALID_FORMAT | 6 | 0 | phone / email / date / name that is not valid | correct the record in Monday later if needed |
| NOTES_NOT_SPLIT | 0 | 23 | old notes could not be split into dated Updates | none — full text posted as one Update |
| NO_FAMILY_MATCH | 0 | 8 | record with no family (C19) → own item in group Needs Review | Bilal / Michelle match it to a family |
| NO_STUDENT_DB | 0 | 4 | test score / college record of a student who never enrolled → no Student DB link | none (guide rule); check if the student should be enrolled |
| STAGE_FALLBACK | 0 | 7 | Student Stage set by a fallback row (C23 rows 12–14) | check the stage |
| UNKNOWN_VALUE | 16 | 15 | value is not a label of the Monday column | Bilal decides: map to a label or leave it in the Legacy Note |
| **Items with at least one error** | **13 / 38** | **54 / 449** | | |

Column schema check over ALL records: **53 cells in 27 records** hold another column's value; 7 of those records are already in Monday (Part C).

---

# PART A — NEW items: Bilal's 16 test cases (10 Dec 2026)

## A1. Summary per case

| Case | Item (case list) | Ontraport record | What it tests | Family (Leads item) | Monday items | Load + match | Case checks |
|---|---|---|---|---|---|---|---|
| 1 | Violet Zimmitti | Students:2049 | Shifted School / Grade / District (FCPS · Longfellow MS · Online (Google)) | Laura Zimmitti [13762872572](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762872572) | 2 | ✅ 2/2 | ✅ 9/9 PASS |
| 2 | Talya Voit | Students:2068 | Shifted School / Grade / District (FCPS · Spring Hill ES · Online (Google)) | Jeff Voit [13762871571](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762871571) | 2 | ✅ 2/2 | ✅ 9/9 PASS |
| 3 | Grace Kane | Students:2048 | Shifted School / Grade / District (APS · Washington-Liberty HS · Referral (Friend)) | Mike Kane [13762884880](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762884880) | 2 | ✅ 2/2 | ✅ 9/9 PASS |
| 4 | Carolina Ferguson | Students:2069 | School 'FCCPS' · Grade / District 'Other' | Aneta Ferguson [13762887859](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762887859) | 2 | ✅ 2/2 | ✅ 4/4 PASS |
| 5 | Madeleine Beyer | Students:2061 | Marketing value in School District (Referral (Word of Mouth)) | Mindy Beyer [13762929672](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762929672) | 4 | ✅ 4/4 | ✅ 5/5 PASS |
| 6 | Gillian Gantz | Students:2062 | Marketing value in School District (Sibling of Current / Past Student) | Renee Gantz [13762886331](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762886331) | 7 | ✅ 7/7 | ✅ 5/5 PASS |
| 7 | Deneyse Kirkpatrick | Contacts:24 | 12-digit international phone | Deneyse Kirkpatrick [13762895149](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762895149) | 3 | ✅ 3/3 | ✅ 2/2 PASS |
| 8 | Mike Kane | Contacts:3807 | Phone 'na' | Mike Kane [13762884880](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762884880) | 2 | ✅ 2/2 | ✅ 2/2 PASS |
| 9 | Contact 6142 | Contacts:6142 | Empty contact: no name, placeholder email | Contact 6142 [13762922933](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762922933) | 1 | ✅ 1/1 | ✅ 4/4 PASS |
| 10 | Rebecca Fishman | Contacts:1844 | State 'Distric' → D.C. | Rebecca Fishman [13762945809](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762945809) | 1 | ✅ 1/1 | ✅ 1/1 PASS |
| 11 | Amrita | Contacts:5610 | Zip '9959' → '09959' | Amrita [13762943500](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762943500) | 1 | ✅ 1/1 | ✅ 1/1 PASS |
| 12 | Nathaniel Godfrey | Students:1715 | Percentile text '99th NRSP, 96th UP' | Jennifer Hall Godfrey [13762918440](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762918440) | 7 | ✅ 7/7 | ✅ 2/2 PASS |
| 13 | Melody Shaylin Savage | Students:2607 | Long text over 2,000 characters | Shaylin Khani-Tafti [13762948041](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762948041) | 2 | ✅ 2/2 | ✅ 2/2 PASS |
| 14 | Silvy Cunha | Pipelines:674 | Package RAMP (not a label) + other packages | Silvy Cunha [13762944662](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762944662) | 4 | ✅ 4/4 | ✅ 3/3 PASS |
| 15 | Case S19 Text repair | Contact 900124 | Broken characters / hidden spaces / phone with extension (offline) | not loaded (row only in the xlsx) | — | — | ✅ 4/4 PASS |
| 16 | S19a Case | Student 900124 | Impossible date / short school name (offline) | not loaded (row only in the xlsx) | — | — | ✅ 2/2 PASS |
| all | all records | — | No new labels · every logged value in a Legacy Note · no API_ERROR | — | — | — | ✅ 3/3 PASS |

## A2. All NEW Monday item IDs (38)

| # | Board | Ontraport record | Monday item | Name | Group | Case | Errors logged | What to do |
|---|---|---|---|---|---|---|---|---|
| 1 | Leads Pipeline | Contacts 3855 | [13762871571](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762871571) | Jeff Voit | Dead | 2 | none | nothing |
| 2 | Leads Pipeline | Contacts 3806 | [13762872572](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762872572) | Laura Zimmitti | Dead | 1 | none | nothing |
| 3 | Leads Pipeline | Contacts 3807 | [13762884880](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762884880) | Mike Kane | Dead | 3, 8 | INVALID_FORMAT 3 | bad format (Primary Home Phone, Secondary Home Phone, Secondary Work Phone) → in Legacy Note; correct in Monday if needed |
| 4 | Leads Pipeline | Contacts 120 | [13762886331](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762886331) | Renee Gantz | Enrolled | 6 | none | nothing |
| 5 | Leads Pipeline | Contacts 3856 | [13762887859](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762887859) | Aneta Ferguson | Dead | 4 | none | nothing |
| 6 | Leads Pipeline | Contacts 24 | [13762895149](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762895149) | Deneyse Kirkpatrick | Dead | 7 | INVALID_FORMAT 1 | bad format (Primary Work Phone) → in Legacy Note; correct in Monday if needed |
| 7 | Leads Pipeline | Contacts 122 | [13762918440](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762918440) | Jennifer Hall Godfrey | Enrolled | 12 | none | nothing |
| 8 | Leads Pipeline | Contacts 6142 | [13762922933](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762922933) | Contact 6142 | Aged Prospect | 9 | INVALID_FORMAT 2 | bad format (Email, Item Name (Guardian Name)) → in Legacy Note; correct in Monday if needed |
| 9 | Leads Pipeline | Contacts 3849 | [13762929672](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762929672) | Mindy Beyer | Enrolled | 5 | UNKNOWN_VALUE 3 | value not a label → in Legacy Note; Bilal decides the label |
| 10 | Leads Pipeline | Contacts 5610 | [13762943500](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762943500) | Amrita | Aged Prospect | 11 | none | nothing |
| 11 | Leads Pipeline | Contacts 3866 | [13762944662](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762944662) | Silvy Cunha | Enrolled | 14 | UNKNOWN_VALUE 4 | value not a label → in Legacy Note; Bilal decides the label |
| 12 | Leads Pipeline | Contacts 1844 | [13762945809](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762945809) | Rebecca Fishman | Dead | 10 | none | nothing |
| 13 | Leads Pipeline | Contacts 5891 | [13762948041](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762948041) | Shaylin Khani-Tafti | Aged Prospect | 13 | none | nothing |
| 14 | Leads Pipeline — Subitems | Students 2049 | [13762891125](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762891125) | Violet Zimmitti | Subitems | 1 | UNKNOWN_VALUE 2 · **COLUMN_MISMATCH 3** | shifted columns: Grade Level holds a School, School Name holds a School District, School District holds a Marketing source → fix in Monday later (correct value is in the Legacy Note) |
| 15 | Leads Pipeline — Subitems | Students 2048 | [13762902541](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762902541) | Grace Kane | Subitems | 3, 8 | UNKNOWN_VALUE 2 · **COLUMN_MISMATCH 3** | shifted columns: Grade Level holds a School, School Name holds a School District, School District holds a Marketing source → fix in Monday later (correct value is in the Legacy Note) |
| 16 | Leads Pipeline — Subitems | Students 1366 | [13762902696](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762902696) | Caleb Guibunda | Subitems | 7 | none | nothing |
| 17 | Leads Pipeline — Subitems | Students 2068 | [13762907664](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762907664) | Talya Voit | Subitems | 2 | UNKNOWN_VALUE 2 · **COLUMN_MISMATCH 3** | shifted columns: Grade Level holds a School, School Name holds a School District, School District holds a Marketing source → fix in Monday later (correct value is in the Legacy Note) |
| 18 | Leads Pipeline — Subitems | Students 110 | [13762912042](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762912042) | Henry Gantz | Subitems | 6 | none | nothing |
| 19 | Leads Pipeline — Subitems | Students 2069 | [13762913450](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762913450) | Carolina Ferguson | Subitems | 4 | UNKNOWN_VALUE 1 · **COLUMN_MISMATCH 1** | shifted columns: School Name holds a School District → fix in Monday later (correct value is in the Legacy Note) |
| 20 | Leads Pipeline — Subitems | Students 16 | [13762922031](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762922031) | Carryington Guibunda | Subitems | 7 | none | nothing |
| 21 | Leads Pipeline — Subitems | Students 2061 | [13762929877](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762929877) | Madeleine Beyer | Subitems | 5 | **COLUMN_MISMATCH 1** | shifted columns: School District holds a Marketing source → fix in Monday later (correct value is in the Legacy Note) |
| 22 | Leads Pipeline — Subitems | Students 2080 | [13762931486](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762931486) | Jack Mendonca | Subitems | 14 | none | nothing |
| 23 | Leads Pipeline — Subitems | Students 2062 | [13762932629](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762932629) | Gillian Gantz | Subitems | 6 | **COLUMN_MISMATCH 1** | shifted columns: School District holds a Marketing source → fix in Monday later (correct value is in the Legacy Note) |
| 24 | Leads Pipeline — Subitems | Students 1715 | [13762939913](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762939913) | Nathaniel Godfrey | Subitems | 12 | none | nothing |
| 25 | Leads Pipeline — Subitems | Students 112 | [13762940169](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762940169) | Jack Godfrey | Subitems | 12 | none | nothing |
| 26 | Leads Pipeline — Subitems | Students 2607 | [13762943929](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762943929) | Melody Shaylin Savage | Subitems | 13 | none | nothing |
| 27 | Student Database | Students 2062 | [13762899321](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13762899321) | Gillian Gantz | Inactive | 6 | UNKNOWN_VALUE 1 · **COLUMN_MISMATCH 1** | shifted columns: School District holds a Marketing source → fix in Monday later (correct value is in the Legacy Note) |
| 28 | Student Database | Students 110 | [13762910044](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13762910044) | Henry Gantz | Inactive | 6 | none | nothing |
| 29 | Student Database | Students 2061 | [13762912695](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13762912695) | Madeleine Beyer | Inactive | 5 | UNKNOWN_VALUE 1 · **COLUMN_MISMATCH 1** | shifted columns: School District holds a Marketing source → fix in Monday later (correct value is in the Legacy Note) |
| 30 | Student Database | Students 1715 | [13762947508](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13762947508) | Nathaniel Godfrey | Inactive | 12 | none | nothing |
| 31 | Student Database | Students 112 | [13762951888](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13762951888) | Jack Godfrey | Inactive | 12 | none | nothing |
| 32 | Student Database | Students 2080 | [13762957974](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13762957974) | Jack Mendonca | Inactive | 14 | none | nothing |
| 33 | Family Database | Contacts 3849 | [13762887095](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13762887095) | Mindy Beyer | Inactive | 5 | none | nothing |
| 34 | Family Database | Contacts 120 | [13762912047](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13762912047) | Renee Gantz | Inactive | 6 | none | nothing |
| 35 | Family Database | Contacts 122 | [13762922800](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13762922800) | Jennifer Hall Godfrey | Inactive | 12 | none | nothing |
| 36 | Family Database | Contacts 3866 | [13762939531](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13762939531) | Silvy Cunha | Inactive | 14 | none | nothing |
| 37 | Test Scores | Students 1715 | [13762922801](https://tutoring-club-of-mclean-team.monday.com/boards/18443447126/pulses/13762922801) | Nathaniel Godfrey | Students | 12 | none | nothing |
| 38 | College Planning | Students 110 | [13762930425](https://tutoring-club-of-mclean-team.monday.com/boards/18443447143/pulses/13762930425) | Henry Gantz | Students | 6 | none | nothing |

## A3. Detail per case — every Monday item and its status

### Case 1 — Violet Zimmitti · Shifted School / Grade / District (FCPS · Longfellow MS · Online (Google))

Test record: **Students:2049**

| Board | Ontraport ID | Account / Student ID | Monday item | Name | Group | Updates | Status | Errors logged | What to do |
|---|---|---|---|---|---|---|---|---|---|
| Leads Pipeline | 3806 | A-001417 | [13762872572](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762872572) | Laura Zimmitti | Dead | 1 | ✅ loaded · matched (131 columns checked, 44 with a value) | none | nothing |
| Leads Pipeline — Subitems | 2049 | A-001417 | [13762891125](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762891125) | Violet Zimmitti | Subitems | 0 | ✅ loaded · matched (17 columns checked, 5 with a value) | UNKNOWN_VALUE 2 · **COLUMN_MISMATCH 3** | shifted columns: Grade Level holds a School, School Name holds a School District, School District holds a Marketing source → fix in Monday later (correct value is in the Legacy Note) |

| Case check | Result | What Monday shows |
|---|---|---|
| subitem created | ✅ PASS | 13762891125 |
| School blank | ✅ PASS |  |
| Grade Level blank | ✅ PASS |  |
| 'FCPS' in Legacy Note | ✅ PASS | Grade Level: Longfellow MS School Name: FCPS First Name: Violet Last Name: Zimmitti Student Email Opt-In: Single Opt-in  |
| 'FCPS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 'Longfellow MS' in Legacy Note | ✅ PASS | Grade Level: Longfellow MS School Name: FCPS First Name: Violet Last Name: Zimmitti Student Email Opt-In: Single Opt-in  |
| 'Longfellow MS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 'Online (Google)' in Legacy Note | ✅ PASS | Grade Level: Longfellow MS School Name: FCPS First Name: Violet Last Name: Zimmitti Student Email Opt-In: Single Opt-in  |
| 'Online (Google)' logged UNKNOWN_VALUE | ✅ PASS |  |

### Case 2 — Talya Voit · Shifted School / Grade / District (FCPS · Spring Hill ES · Online (Google))

Test record: **Students:2068**

| Board | Ontraport ID | Account / Student ID | Monday item | Name | Group | Updates | Status | Errors logged | What to do |
|---|---|---|---|---|---|---|---|---|---|
| Leads Pipeline | 3855 | A-001461 | [13762871571](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762871571) | Jeff Voit | Dead | 0 | ✅ loaded · matched (131 columns checked, 23 with a value) | none | nothing |
| Leads Pipeline — Subitems | 2068 | A-001461 | [13762907664](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762907664) | Talya Voit | Subitems | 0 | ✅ loaded · matched (17 columns checked, 5 with a value) | UNKNOWN_VALUE 2 · **COLUMN_MISMATCH 3** | shifted columns: Grade Level holds a School, School Name holds a School District, School District holds a Marketing source → fix in Monday later (correct value is in the Legacy Note) |

| Case check | Result | What Monday shows |
|---|---|---|
| subitem created | ✅ PASS | 13762907664 |
| School blank | ✅ PASS |  |
| Grade Level blank | ✅ PASS |  |
| 'FCPS' in Legacy Note | ✅ PASS | Grade Level: Spring Hill ES School Name: FCPS First Name: Talya Last Name: Voit Student Email Opt-In: Single Opt-in Stud |
| 'FCPS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 'Spring Hill ES' in Legacy Note | ✅ PASS | Grade Level: Spring Hill ES School Name: FCPS First Name: Talya Last Name: Voit Student Email Opt-In: Single Opt-in Stud |
| 'Spring Hill ES' logged UNKNOWN_VALUE | ✅ PASS |  |
| 'Online (Google)' in Legacy Note | ✅ PASS | Grade Level: Spring Hill ES School Name: FCPS First Name: Talya Last Name: Voit Student Email Opt-In: Single Opt-in Stud |
| 'Online (Google)' logged UNKNOWN_VALUE | ✅ PASS |  |

### Case 3 — Grace Kane · Shifted School / Grade / District (APS · Washington-Liberty HS · Referral (Friend))

Test record: **Students:2048**

| Board | Ontraport ID | Account / Student ID | Monday item | Name | Group | Updates | Status | Errors logged | What to do |
|---|---|---|---|---|---|---|---|---|---|
| Leads Pipeline | 3807 | A-001418 | [13762884880](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762884880) | Mike Kane | Dead | 1 | ✅ loaded · matched (131 columns checked, 61 with a value) | INVALID_FORMAT 3 | bad format (Primary Home Phone, Secondary Home Phone, Secondary Work Phone) → in Legacy Note; correct in Monday if needed |
| Leads Pipeline — Subitems | 2048 | A-001418 | [13762902541](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762902541) | Grace Kane | Subitems | 0 | ✅ loaded · matched (17 columns checked, 6 with a value) | UNKNOWN_VALUE 2 · **COLUMN_MISMATCH 3** | shifted columns: Grade Level holds a School, School Name holds a School District, School District holds a Marketing source → fix in Monday later (correct value is in the Legacy Note) |

| Case check | Result | What Monday shows |
|---|---|---|
| subitem created | ✅ PASS | 13762902541 |
| School blank | ✅ PASS |  |
| Grade Level blank | ✅ PASS |  |
| 'APS' in Legacy Note | ✅ PASS | Grade Level: Washington-Liberty HS (Washington Lee HS, W&L HS) School Name: APS First Name: Grace Last Name: Kane Studen |
| 'APS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 'Washington-Liberty HS' in Legacy Note | ✅ PASS | Grade Level: Washington-Liberty HS (Washington Lee HS, W&L HS) School Name: APS First Name: Grace Last Name: Kane Studen |
| 'Washington-Liberty HS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 'Referral (Friend)' in Legacy Note | ✅ PASS | Grade Level: Washington-Liberty HS (Washington Lee HS, W&L HS) School Name: APS First Name: Grace Last Name: Kane Studen |
| 'Referral (Friend)' logged UNKNOWN_VALUE | ✅ PASS |  |

### Case 4 — Carolina Ferguson · School 'FCCPS' · Grade / District 'Other'

Test record: **Students:2069**

| Board | Ontraport ID | Account / Student ID | Monday item | Name | Group | Updates | Status | Errors logged | What to do |
|---|---|---|---|---|---|---|---|---|---|
| Leads Pipeline | 3856 | A-001462 | [13762887859](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762887859) | Aneta Ferguson | Dead | 1 | ✅ loaded · matched (131 columns checked, 35 with a value) | none | nothing |
| Leads Pipeline — Subitems | 2069 | A-001462 | [13762913450](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762913450) | Carolina Ferguson | Subitems | 0 | ✅ loaded · matched (17 columns checked, 6 with a value) | UNKNOWN_VALUE 1 · **COLUMN_MISMATCH 1** | shifted columns: School Name holds a School District → fix in Monday later (correct value is in the Legacy Note) |

| Case check | Result | What Monday shows |
|---|---|---|
| School blank | ✅ PASS |  |
| 'FCCPS' in Legacy Note | ✅ PASS | School Name: FCCPS First Name: Carolina Last Name: Ferguson Grade Level: Other School - Other: Oak Street ES School Dist |
| Grade Level = Other | ✅ PASS | Other |
| School District 'Other' kept (C20 line, never-enrolled) | ✅ PASS |  |

### Case 5 — Madeleine Beyer · Marketing value in School District (Referral (Word of Mouth))

Test record: **Students:2061**

| Board | Ontraport ID | Account / Student ID | Monday item | Name | Group | Updates | Status | Errors logged | What to do |
|---|---|---|---|---|---|---|---|---|---|
| Leads Pipeline | 3849 | A-001455 | [13762929672](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762929672) | Mindy Beyer | Enrolled | 0 | ✅ loaded · matched (131 columns checked, 77 with a value) | UNKNOWN_VALUE 3 | value not a label → in Legacy Note; Bilal decides the label |
| Leads Pipeline — Subitems | 2061 | A-001455 | [13762929877](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762929877) | Madeleine Beyer | Subitems | 0 | ✅ loaded · matched (17 columns checked, 11 with a value) | **COLUMN_MISMATCH 1** | shifted columns: School District holds a Marketing source → fix in Monday later (correct value is in the Legacy Note) |
| Student Database | 2061 | S-000813 | [13762912695](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13762912695) | Madeleine Beyer | Inactive | 0 | ✅ loaded · matched (93 columns checked, 45 with a value) | UNKNOWN_VALUE 1 · **COLUMN_MISMATCH 1** | shifted columns: School District holds a Marketing source → fix in Monday later (correct value is in the Legacy Note) |
| Family Database | 3849 | A-001455 | [13762887095](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13762887095) | Mindy Beyer | Inactive | 0 | ✅ loaded · matched (9 columns checked, 7 with a value) | none | nothing |

| Case check | Result | What Monday shows |
|---|---|---|
| Student DB item created | ✅ PASS | 13762912695 |
| School loads normally | ✅ PASS | Washington-Liberty HS (W&L HS, formerly Washington Lee HS) |
| 'Referral (Word of Mouth)' in Legacy Note | ✅ PASS | Date Modified (Ontraport): 05/24/2023 Date Added (Ontraport): 10/04/2022 School District: Referral (Word of Mouth) |
| logged UNKNOWN_VALUE | ✅ PASS |  |
| District = school's district (rev 9 B2) — not the marketing value | ✅ PASS | APS |

### Case 6 — Gillian Gantz · Marketing value in School District (Sibling of Current / Past Student)

Test record: **Students:2062**

| Board | Ontraport ID | Account / Student ID | Monday item | Name | Group | Updates | Status | Errors logged | What to do |
|---|---|---|---|---|---|---|---|---|---|
| Leads Pipeline | 120 | A-000860 | [13762886331](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762886331) | Renee Gantz | Enrolled | 1 | ✅ loaded · matched (131 columns checked, 86 with a value) | none | nothing |
| Leads Pipeline — Subitems | 110 | A-000860 | [13762912042](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762912042) | Henry Gantz | Subitems | 0 | ✅ loaded · matched (17 columns checked, 6 with a value) | none | nothing |
| Leads Pipeline — Subitems | 2062 | A-000860 | [13762932629](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762932629) | Gillian Gantz | Subitems | 0 | ✅ loaded · matched (17 columns checked, 8 with a value) | **COLUMN_MISMATCH 1** | shifted columns: School District holds a Marketing source → fix in Monday later (correct value is in the Legacy Note) |
| Student Database | 2062 | S-000814 | [13762899321](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13762899321) | Gillian Gantz | Inactive | 0 | ✅ loaded · matched (93 columns checked, 39 with a value) | UNKNOWN_VALUE 1 · **COLUMN_MISMATCH 1** | shifted columns: School District holds a Marketing source → fix in Monday later (correct value is in the Legacy Note) |
| Student Database | 110 | S-000667 | [13762910044](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13762910044) | Henry Gantz | Inactive | 0 | ✅ loaded · matched (93 columns checked, 32 with a value) | none | nothing |
| Family Database | 120 | A-000860 | [13762912047](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13762912047) | Renee Gantz | Inactive | 0 | ✅ loaded · matched (9 columns checked, 7 with a value) | none | nothing |
| College Planning | 110 | A-000860 | [13762930425](https://tutoring-club-of-mclean-team.monday.com/boards/18443447143/pulses/13762930425) | Henry Gantz | Students | 0 | ✅ loaded · matched (53 columns checked, 6 with a value) | none | nothing |

| Case check | Result | What Monday shows |
|---|---|---|
| Student DB item created | ✅ PASS | 13762899321 |
| School loads normally | ✅ PASS | Yorktown HS |
| 'Sibling of Current / Past Student' in Legacy Note | ✅ PASS | Date Modified (Ontraport): 06/22/2023 Date Added (Ontraport): 10/05/2022 School District: Sibling of Current / Past Stud |
| logged UNKNOWN_VALUE | ✅ PASS |  |
| District = school's district (rev 9 B2) — not the marketing value | ✅ PASS | APS |

### Case 7 — Deneyse Kirkpatrick · 12-digit international phone

Test record: **Contacts:24**

| Board | Ontraport ID | Account / Student ID | Monday item | Name | Group | Updates | Status | Errors logged | What to do |
|---|---|---|---|---|---|---|---|---|---|
| Leads Pipeline | 24 | A-000880 | [13762895149](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762895149) | Deneyse Kirkpatrick | Dead | 1 | ✅ loaded · matched (131 columns checked, 22 with a value) | INVALID_FORMAT 1 | bad format (Primary Work Phone) → in Legacy Note; correct in Monday if needed |
| Leads Pipeline — Subitems | 1366 | A-000880 | [13762902696](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762902696) | Caleb Guibunda | Subitems | 0 | ✅ loaded · matched (17 columns checked, 4 with a value) | none | nothing |
| Leads Pipeline — Subitems | 16 | A-000880 | [13762922031](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762922031) | Carryington Guibunda | Subitems | 0 | ✅ loaded · matched (17 columns checked, 4 with a value) | none | nothing |

| Case check | Result | What Monday shows |
|---|---|---|
| family item created | ✅ PASS | 13762895149 |
| phone loaded only if Monday accepted it, else Legacy Note + INVALID_FORMAT | ✅ PASS | column='244942440528' · in note=False |

### Case 8 — Mike Kane · Phone 'na'

Test record: **Contacts:3807**

| Board | Ontraport ID | Account / Student ID | Monday item | Name | Group | Updates | Status | Errors logged | What to do |
|---|---|---|---|---|---|---|---|---|---|
| Leads Pipeline | 3807 | A-001418 | [13762884880](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762884880) | Mike Kane | Dead | 1 | ✅ loaded · matched (131 columns checked, 61 with a value) | INVALID_FORMAT 3 | bad format (Primary Home Phone, Secondary Home Phone, Secondary Work Phone) → in Legacy Note; correct in Monday if needed |
| Leads Pipeline — Subitems | 2048 | A-001418 | [13762902541](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762902541) | Grace Kane | Subitems | 0 | ✅ loaded · matched (17 columns checked, 6 with a value) | UNKNOWN_VALUE 2 · **COLUMN_MISMATCH 3** | shifted columns: Grade Level holds a School, School Name holds a School District, School District holds a Marketing source → fix in Monday later (correct value is in the Legacy Note) |

| Case check | Result | What Monday shows |
|---|---|---|
| family item created | ✅ PASS | 13762884880 |
| phone loaded only if Monday accepted it, else Legacy Note + INVALID_FORMAT | ✅ PASS | column='' · in note=True |

### Case 9 — Contact 6142 · Empty contact: no name, placeholder email

Test record: **Contacts:6142**

| Board | Ontraport ID | Account / Student ID | Monday item | Name | Group | Updates | Status | Errors logged | What to do |
|---|---|---|---|---|---|---|---|---|---|
| Leads Pipeline | 6142 | A-002470 | [13762922933](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762922933) | Contact 6142 | Aged Prospect | 0 | ✅ loaded · matched (131 columns checked, 12 with a value) | INVALID_FORMAT 2 | bad format (Email, Item Name (Guardian Name)) → in Legacy Note; correct in Monday if needed |

| Case check | Result | What Monday shows |
|---|---|---|
| item created with a fallback name | ✅ PASS | Contact 6142 |
| Email blank | ✅ PASS |  |
| placeholder email in Legacy Note | ✅ PASS | Date Modified (Ontraport): 10/02/2026 Email: <Contact's+E-mail> |
| logged INVALID_FORMAT | ✅ PASS |  |

### Case 10 — Rebecca Fishman · State 'Distric' → D.C.

Test record: **Contacts:1844**

| Board | Ontraport ID | Account / Student ID | Monday item | Name | Group | Updates | Status | Errors logged | What to do |
|---|---|---|---|---|---|---|---|---|---|
| Leads Pipeline | 1844 | A-001223 | [13762945809](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762945809) | Rebecca Fishman | Dead | 1 | ✅ loaded · matched (131 columns checked, 26 with a value) | none | nothing |

| Case check | Result | What Monday shows |
|---|---|---|
| 'Distric' → D.C. (B1 Primary State rule) | ✅ PASS | D.C. |

### Case 11 — Amrita · Zip '9959' → '09959'

Test record: **Contacts:5610**

| Board | Ontraport ID | Account / Student ID | Monday item | Name | Group | Updates | Status | Errors logged | What to do |
|---|---|---|---|---|---|---|---|---|---|
| Leads Pipeline | 5610 | A-001978 | [13762943500](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762943500) | Amrita | Aged Prospect | 0 | ✅ loaded · matched (131 columns checked, 26 with a value) | none | nothing |

| Case check | Result | What Monday shows |
|---|---|---|
| Zip '9959' → '09959' | ✅ PASS | 09959 |

### Case 12 — Nathaniel Godfrey · Percentile text '99th NRSP, 96th UP'

Test record: **Students:1715**

| Board | Ontraport ID | Account / Student ID | Monday item | Name | Group | Updates | Status | Errors logged | What to do |
|---|---|---|---|---|---|---|---|---|---|
| Leads Pipeline | 122 | A-000569 | [13762918440](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762918440) | Jennifer Hall Godfrey | Enrolled | 1 | ✅ loaded · matched (131 columns checked, 42 with a value) | none | nothing |
| Leads Pipeline — Subitems | 1715 | A-000569 | [13762939913](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762939913) | Nathaniel Godfrey | Subitems | 0 | ✅ loaded · matched (17 columns checked, 5 with a value) | none | nothing |
| Leads Pipeline — Subitems | 112 | A-000569 | [13762940169](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762940169) | Jack Godfrey | Subitems | 0 | ✅ loaded · matched (17 columns checked, 6 with a value) | none | nothing |
| Student Database | 1715 | S-000613 | [13762947508](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13762947508) | Nathaniel Godfrey | Inactive | 1 | ✅ loaded · matched (93 columns checked, 32 with a value) | none | nothing |
| Student Database | 112 | S-000466 | [13762951888](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13762951888) | Jack Godfrey | Inactive | 1 | ✅ loaded · matched (93 columns checked, 34 with a value) | none | nothing |
| Family Database | 122 | A-000569 | [13762922800](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13762922800) | Jennifer Hall Godfrey | Inactive | 0 | ✅ loaded · matched (9 columns checked, 7 with a value) | none | nothing |
| Test Scores | 1715 | A-000569 | [13762922801](https://tutoring-club-of-mclean-team.monday.com/boards/18443447126/pulses/13762922801) | Nathaniel Godfrey | Students | 0 | ✅ loaded · matched (143 columns checked, 13 with a value) | none | nothing |

| Case check | Result | What Monday shows |
|---|---|---|
| Composite Percentile = 99 | ✅ PASS | 99 |
| full text in Notes - Ac.SAT 1 | ✅ PASS | Submission2 by MSS 2/14/23 · Composite Percentile (Ontraport): 99th NRSP, 96th UP |

### Case 13 — Melody Shaylin Savage · Long text over 2,000 characters

Test record: **Students:2607**

| Board | Ontraport ID | Account / Student ID | Monday item | Name | Group | Updates | Status | Errors logged | What to do |
|---|---|---|---|---|---|---|---|---|---|
| Leads Pipeline | 5891 | A-002230 | [13762948041](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762948041) | Shaylin Khani-Tafti | Aged Prospect | 1 | ✅ loaded · matched (131 columns checked, 57 with a value) | none | nothing |
| Leads Pipeline — Subitems | 2607 | A-002230 | [13762943929](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762943929) | Melody Shaylin Savage | Subitems | 2 | ✅ loaded · matched (17 columns checked, 10 with a value) | none | nothing |

| Case check | Result | What Monday shows |
|---|---|---|
| column = first 1,900 chars + '… (full text in Updates)' | ✅ PASS | 1893 chars |
| full text posted as an Update | ✅ PASS | 2 update(s) |

### Case 14 — Silvy Cunha · Package RAMP (not a label) + other packages

Test record: **Pipelines:674**

| Board | Ontraport ID | Account / Student ID | Monday item | Name | Group | Updates | Status | Errors logged | What to do |
|---|---|---|---|---|---|---|---|---|---|
| Leads Pipeline | 3866 | A-001471 | [13762944662](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13762944662) | Silvy Cunha | Enrolled | 0 | ✅ loaded · matched (131 columns checked, 76 with a value) | UNKNOWN_VALUE 4 | value not a label → in Legacy Note; Bilal decides the label |
| Leads Pipeline — Subitems | 2080 | A-001471 | [13762931486](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762931486) | Jack Mendonca | Subitems | 0 | ✅ loaded · matched (17 columns checked, 11 with a value) | none | nothing |
| Student Database | 2080 | S-000821 | [13762957974](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13762957974) | Jack Mendonca | Inactive | 1 | ✅ loaded · matched (93 columns checked, 37 with a value) | none | nothing |
| Family Database | 3866 | A-001471 | [13762939531](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13762939531) | Silvy Cunha | Inactive | 0 | ✅ loaded · matched (9 columns checked, 7 with a value) | none | nothing |

| Case check | Result | What Monday shows |
|---|---|---|
| RAMP not loaded, other packages loaded | ✅ PASS | Month-to-month Guided Study Hall, Prepay (192 hours), Prepay (160 hours), Prepay (128 hours) |
| RAMP in Legacy Note | ✅ PASS |  |
| logged UNKNOWN_VALUE | ✅ PASS |  |

### Case 15 — offline checks (no Monday item)

| Check | Result | Detail |
|---|---|---|
| offline: 'Directorâ€™s Office' repaired | ✅ PASS | Director’s Office |
| offline: email with 'Â' + hidden space cleaned and valid | ✅ PASS | 'jane@mail.com' |
| offline: phone '703-555-1234 x12' not a clean phone (→ Monday reject → Legacy Note) | ✅ PASS | ('703555123412', False) |
| offline: '_x000D_' removed from notes | ✅ PASS | a b |

### Case 16 — offline checks (no Monday item)

| Check | Result | Detail |
|---|---|---|
| offline: '2-30-2023' is not a date (→ blank + Legacy Note + INVALID_FORMAT) | ✅ PASS |  |
| offline: 'Hamm MS' → Dorothy Hamm MS | ✅ PASS | ('Dorothy Hamm MS (Hamm MS)', '') |

### Case all — whole run

| Check | Result | Detail |
|---|---|---|
| no new label created (School, Grade, District, State, Source, Packages) | ✅ PASS | counts unchanged |
| every UNKNOWN_VALUE / INVALID_FORMAT value of these records is in a Legacy Note | ✅ PASS | all found |
| no API_ERROR for these records | ✅ PASS |  |

---

# PART B — PREVIOUS items (earlier test loads, not the 16 cases)

Loaded on 09–10 Dec by the 10-family test and the rule-coverage sample (`migrate.py --first 10` / `--sample`); last full check: 25,631 columns compared, 0 differences after the fixes. One row per family.

## B1. Previous families (one row per family)

Items per board: Leads Pipeline 122 · Leads Pipeline — Subitems 167 · Student Database 89 · Family Database 59 · Test Scores 5 · College Planning 7 · **total 449**

| # | Family (Leads item) | Contact ID | Account ID | Leads item | Group | Pipelines | Students | Family DB item | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Abdul Hameed | 5515 | A-001888 | [13753148662](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753148662) | Aged Prospect | 1163 | — | — | ✅ in Monday |
| 2 | Dolores Boda | 4029 | A-000393 | [13753148972](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753148972) | Enrolled | — | 74 | [13753186129](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753186129) | ✅ in Monday |
| 3 | Susan Dimock | 8 | A-000865 | [13753154655](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753154655) | Dead | 423 | 1721 | — | ✅ in Monday |
| 4 | Kathleen Wiederman | 1826 | A-001207 | [13753170724](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753170724) | Dead | 350 | — | — | ✅ in Monday |
| 5 | Mary Sue Dahill | 2 | A-000649 | [13753170731](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753170731) | Enrolled | — | 744 | [13753160951](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753160951) | ✅ in Monday |
| 6 | Cathy Fang | 1825 | A-001206 | [13753175455](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753175455) | Dead | 349 | 1726, 1727 | — | ✅ in Monday |
| 7 | Mary Brown | 1838 | A-001218 | [13753180869](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753180869) | Dead | 362 | — | — | ✅ in Monday |
| 8 | Lauren Lemay | 37 | A-000899 | [13753181076](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753181076) | Enrolled | 20 | 27, 28, 29 | [13753215906](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753215906) | ✅ in Monday |
| 9 | Marie Gauthiez | 18 | A-000875 | [13753183716](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753183716) | Dead | — | 11 | — | ✅ in Monday |
| 10 | Alycia Kiley | 6167 | A-002494 | [13753200389](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753200389) | Results Meeting Scheduled | 1859 | 2786, 2787 | — | ✅ in Monday |
| 11 | KD Brar | 36 | A-000893 | [13753422233](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753422233) | Dead | 22 | 25, 26 | — | ✅ in Monday |
| 12 | Jessica Kahn | 5360 | A-001750 | [13753429843](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753429843) | Enrolled | 996 | 2307, 2308, 2309 | [13753585823](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753585823) | ✅ in Monday |
| 13 | Catherine Hood | 51 | A-000544 | [13753430167](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753430167) | Enrolled | 573 | 45, 1992 | [13753555006](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753555006) | ✅ in Monday |
| 14 | Jinha Park | 6139 | A-002467 | [13753432337](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753432337) | Inquiry Completed | 1836 | 2767 | — | ✅ in Monday |
| 15 | Massie Soltani | 777 | A-000518 | [13753432777](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753432777) | Enrolled | 1306, 407 | 834, 1517 | [13753575037](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753575037) | ✅ in Monday |
| 16 | Raha Rahebi | 1523 | A-001080 | [13753433186](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753433186) | Aged Prospect | 1304, 135 | 1505, 2428 | [13753531649](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753531649) | ✅ in Monday |
| 17 | Sahar Aletharari | 1755 | A-001177 | [13753433252](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753433252) | Aged Prospect | 851, 295 | 1692, 2197, 2198 | — | ✅ in Monday |
| 18 | Aditya Kadiyala | 6156 | A-002483 | [13753433287](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753433287) | Evaluation Scheduled | 1851 | 2782 | — | ✅ in Monday |
| 19 | Anne Dailey | 1134 | A-000688 | [13753433308](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753433308) | Enrolled | 1546, 1341 | 1183 | [13753537782](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753537782) | ✅ in Monday |
| 20 | Maritsa Bailey | 52 | A-000855 | [13753433310](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753433310) | Enrolled | — | 46 | [13753541903](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753541903) | ✅ in Monday |
| 21 | Bruce Abt | 23 | A-000879 | [13753433713](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753433713) | Dead | 824 | 15 | — | ✅ in Monday |
| 22 | Kum Weklar | 6155 | A-002482 | [13753434166](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753434166) | Lead | 1850 | — | — | ✅ in Monday |
| 23 | Marisa Fenn | 1754 | A-001176 | [13753434266](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753434266) | Maybe Later | 294 | 1693 | — | ✅ in Monday |
| 24 | Kristin Murphy | 5307 | A-001698 | [13753434706](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753434706) | Enrolled | 941 | 2271, 2272 | — | ✅ in Monday |
| 25 | Jakia Khan | 1837 | A-001217 | [13753435147](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753435147) | Aged Prospect | 1660, 361 | 1730 | — | ✅ in Monday |
| 26 | Amy Rowe | 5663 | A-002025 | [13753435205](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753435205) | Enrolled | 1662, 1525, 1333 | 2475, 2636 | [13753554365](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753554365) | ✅ in Monday |
| 27 | Smita Amin | 50 | A-000140 | [13753435208](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753435208) | Enrolled | — | 44, 336 | [13753528324](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753528324) | ✅ in Monday |
| 28 | Evelyn Carhuaricra | 613 | A-000246 | [13753435379](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753435379) | Maybe Later | 564 | 676, 1983 | — | ✅ in Monday |
| 29 | Janise Nichols | 1154 | A-000574 | [13753435380](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753435380) | Maybe Later | 290 | 1690, 1691 | — | ✅ in Monday |
| 30 | Kelly Overman | 9 | A-000870 | [13753435543](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753435543) | Dead | 12 | 5 | — | ✅ in Monday |
| 31 | Anh Finnerty | 40 | A-000897 | [13753435851](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753435851) | Aged Prospect | — | 31 | [13753555541](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753555541) | ✅ in Monday |
| 32 | Megan Patrick | 5005 | A-000527 | [13753435885](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753435885) | Dead | 321, 304 | 1703 | — | ✅ in Monday |
| 33 | Kaveeta Vasisht | 5536 | A-001908 | [13753436269](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753436269) | Aged Prospect | 1184 | 2408 | — | ✅ in Monday |
| 34 | Ritchtest 08112023 | 5334 | A-001725 | [13753440288](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753440288) | Aged Prospect | — | — | — | ✅ in Monday |
| 35 | Sheena Patel | 1058 | A-000436 | [13753442629](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753442629) | Aged Prospect | 1609, 1523, 581 | 1107 | — | ✅ in Monday |
| 36 | Glenda Flores | 405 | A-000033 | [13753442929](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753442929) | Enrolled | 1644, 1179, 148 | 469, 1523 | [13753537588](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753537588) | ✅ in Monday |
| 37 | Mrinal Oberoi | 22 | A-000878 | [13753443014](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443014) | Aged Prospect | 1001 | 14 | — | ✅ in Monday |
| 38 | Rebekah Johnson | 31 | A-000887 | [13753443144](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443144) | Dead | — | 21 | — | ✅ in Monday |
| 39 | Suzanne May | 20 | A-000784 | [13753443150](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443150) | Enrolled | — | 12, 66 | [13753528321](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753528321) | ✅ in Monday |
| 40 | testparent new | 5284 | A-001675 | [13753443288](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443288) | Aged Prospect | 918 | — | — | ✅ in Monday |
| 41 | Joe Snyder | 6165 | A-002492 | [13753443299](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443299) | Evaluation Scheduled | 1857 | 2783 | — | ✅ in Monday |
| 42 | Kelly Brickley | 62 | A-000700 | [13753443712](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443712) | Enrolled | — | 56, 778 | [13753556517](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753556517) | ✅ in Monday |
| 43 | Earl Pinto | 1522 | A-001079 | [13753443765](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443765) | Aged Prospect | 1681, 133 | 1534, 2075 | [13753531764](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753531764) | ✅ in Monday |
| 44 | Melanie Karageorgos (Donaldson) | 433 | A-000066 | [13753443786](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443786) | Dead | 676, 274 | 497 | [13753553630](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753553630) | ✅ in Monday |
| 45 | Emily Foster | 1681 | A-001112 | [13753443849](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443849) | Enrolled | 1655, 187 | 1631, 2634, 2768 | [13753579632](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753579632) | ✅ in Monday |
| 46 | Jaycee Chang | 1938 | A-001294 | [13753443951](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443951) | Event Visitor | 487 | 1896 | — | ✅ in Monday |
| 47 | Fatima | 6150 | A-002477 | [13753444068](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753444068) | Lead | 1845 | — | — | ✅ in Monday |
| 48 | Karim Fadel | 6158 | A-002485 | [13753444072](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753444072) | Results Meeting Scheduled | 1854 | 2781 | [13753555797](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753555797) | ✅ in Monday |
| 49 | Family unknown – Pipeline 1065 | (Pipelines 1065) | A-001626 | [13753446600](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753446600) | Needs Review | 1065 | — | — | ✅ in Monday |
| 50 | Elizabeth Boehm | 5503 | A-001876 | [13753447272](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753447272) | Maybe Later | 1151 | 2391 | — | ✅ in Monday |
| 51 | Family unknown – Jinlei Lin | (Students 758) | A-000754 | [13753447295](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753447295) | Needs Review | 758 | 758 | — | ✅ in Monday |
| 52 | Erwin Deininger | 1781 | A-001195 | [13753447307](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753447307) | Enrolled | — | 852, 1710 | [13753560074](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753560074) | ✅ in Monday |
| 53 | Family unknown – Christian Herald | (Students 759) | A-000685 | [13753447310](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753447310) | Needs Review | 759 | 759 | — | ✅ in Monday |
| 54 | Reena Borwankar | 60 | A-000497 | [13753447805](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753447805) | Enrolled | 109 | 75, 76 | [13753553736](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753553736) | ✅ in Monday |
| 55 | Antonia Menezes | 1701 | A-001130 | [13753447808](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753447808) | Dead | 216 | 1648 | — | ✅ in Monday |
| 56 | Family unknown – Student 1499 | (Students 1499) | A-002509 | [13753448054](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753448054) | Needs Review | 1499 | 1499 | — | ✅ in Monday |
| 57 | Kim Rosenthal | 14 | A-000868 | [13753452381](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753452381) | Dead | — | 1393 | — | ✅ in Monday |
| 58 | Alisa Blum | 58 | A-000492 | [13753452596](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753452596) | Enrolled | — | 52 | [13753538493](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753538493) | ✅ in Monday |
| 59 | Greg Salvaggio | 6166 | A-002493 | [13753452685](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753452685) | Evaluation Scheduled | 1858 | 2785 | — | ✅ in Monday |
| 60 | Heesung Lee | 6145 | A-002472 | [13753452880](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753452880) | Results Meeting Completed – Decision Pending | 1840 | 2771 | [13753605470](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753605470) | ✅ in Monday |
| 61 | Julie Kim | 6149 | A-002476 | [13753452932](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753452932) | Lead | 1844 | — | — | ✅ in Monday |
| 62 | Francesca OReilly | 29 | A-000885 | [13753453033](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753453033) | Enrolled | — | 19 | [13753553613](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753553613) | ✅ in Monday |
| 63 | Zhongrui Deng | 6151 | A-002478 | [13753453084](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753453084) | Results Meeting Completed – Decision Pending | 1846 | 2778, 2779 | [13753585855](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753585855) | ✅ in Monday |
| 64 | Catherine Blakley | 56 | A-000306 | [13753453154](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753453154) | Enrolled | — | 50, 51 | [13753553333](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753553333) | ✅ in Monday |
| 65 | Dan Gao | 785 | A-000714 | [13753453198](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753453198) | Enrolled | 1426, 153 | 842, 2527 | [13753604931](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753604931) | ✅ in Monday |
| 66 | Sami Sadiq | 1946 | A-001300 | [13753453228](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753453228) | Event Visitor | 494 | 1903 | — | ✅ in Monday |
| 67 | Corina Alvarez | 1836 | A-001216 | [13753453436](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753453436) | Maybe Later | 360 | 1729 | — | ✅ in Monday |
| 68 | Lauren Leppert | 6147 | A-002474 | [13753453527](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753453527) | Results Meeting Completed – Decision Pending | 1842 | 2772 | [13753541355](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753541355) | ✅ in Monday |
| 69 | Johne Mitchell | 1910 | A-001271 | [13753453551](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753453551) | Enrolled | 461 | 1855, 1856, 1857, 1858 | [13753575881](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753575881) | ✅ in Monday |
| 70 | Aubrey Vaughan | 1942 | A-001297 | [13753454281](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753454281) | Event Visitor | 490 | 1899 | — | ✅ in Monday |
| 71 | Timothy Morrison | 1758 | A-001180 | [13753464412](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753464412) | Results Meeting Scheduled | 1838, 300 | 1704 | [13753555003](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753555003) | ✅ in Monday |
| 72 | Claudine Rizk | 220 | A-000646 | [13753464566](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753464566) | Aged Prospect | 862 | 153 | [13753531779](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753531779) | ✅ in Monday |
| 73 | Rosa Gomez | 49 | A-000750 | [13753464622](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753464622) | Enrolled | — | 41 | [13753528476](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753528476) | ✅ in Monday |
| 74 | Vanessa Buchko | 6153 | A-002480 | [13753464697](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753464697) | Results Meeting Scheduled | 1848 | 2775 | — | ✅ in Monday |
| 75 | Monika McKenzie | 5408 | A-001798 | [13753464750](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753464750) | Aged Prospect | 1374, 1047 | 2347, 2645 | [13753528473](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753528473) | ✅ in Monday |
| 76 | Chree Hansen | 6 | A-000863 | [13753464753](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753464753) | Dead | — | 3, 1278 | — | ✅ in Monday |
| 77 | Lauren Oursler | 194 | A-000905 | [13753464971](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753464971) | Enrolled | 31 | 127, 1378 | [13753585426](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753585426) | ✅ in Monday |
| 78 | Ester Flores | 375 | A-000023 | [13753464974](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753464974) | Dead | 624 | 439, 440 | [13753558902](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753558902) | ✅ in Monday |
| 79 | Linda Oatley | 1941 | A-001296 | [13753465110](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753465110) | Event Visitor | 491 | 1900 | — | ✅ in Monday |
| 80 | Gregg Pane | 1449 | A-001027 | [13753465153](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753465153) | Maybe Later | 55 | 1596 | — | ✅ in Monday |
| 81 | Kristopher Campbell | 7 | A-000850 | [13753465812](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753465812) | Enrolled | 11 | 4, 60 | [13753579638](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753579638) | ✅ in Monday |
| 82 | Christie Garton | 1897 | A-001261 | [13753466568](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753466568) | Enrolled | 391 | 1833 | [13753605433](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753605433) | ✅ in Monday |
| 83 | Renata Raeder | 965 | A-000399 | [13753467508](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753467508) | Aged Prospect | 1227 | 1014, 1263 | — | ✅ in Monday |
| 84 | Josephine Bujnowski | 63 | A-000781 | [13753468625](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753468625) | Enrolled | — | 78 | [13753556548](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753556548) | ✅ in Monday |
| 85 | Gwendolyn Nixon | 6054 | A-002388 | [13753468762](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753468762) | Evaluation Scheduled | 1756 | 2690, 2791 | — | ✅ in Monday |
| 86 | Tammy Holleman | 6171 | A-002498 | [13753468933](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753468933) | Results Meeting Completed – Decision Pending | 1862 | 2790 | — | ✅ in Monday |
| 87 | Lindsey Ohle | 6170 | A-002497 | [13753469153](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469153) | Evaluation Scheduled | 1861 | 2789 | — | ✅ in Monday |
| 88 | Alison Bennett | 1830 | A-001211 | [13753469170](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469170) | Aged Prospect | 1233, 354 | 1732, 1867 | — | ✅ in Monday |
| 89 | Kara Suthard | 6154 | A-002481 | [13753469254](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469254) | Results Meeting Completed – Decision Pending | 1849 | 2776 | — | ✅ in Monday |
| 90 | Parent of ritchde buggingapi test 2 | 3850 | A-001456 | [13753469383](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469383) | Dead | 970 | 2082, 2092 | — | ✅ in Monday |
| 91 | Noman Hafez | 6168 | A-002495 | [13753469432](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469432) | Results Meeting Scheduled | 1860 | 2788 | — | ✅ in Monday |
| 92 | Jennifer Fong | 1944 | A-001298 | [13753469595](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469595) | Event Visitor | 493 | 1902 | — | ✅ in Monday |
| 93 | Amanda Sheckman | 1481 | A-001050 | [13753469642](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469642) | Enrolled | 1334, 80 | 1490, 2467 | [13753553593](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753553593) | ✅ in Monday |
| 94 | Jennifer Yu | 1554 | A-001096 | [13753469646](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469646) | Enrolled | 1046, 166 | 1506, 1671, 2339 | [13753536697](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753536697) | ✅ in Monday |
| 95 | Carla Abba | 1947 | A-000743 | [13753469803](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469803) | Event Visitor | 495 | 1299, 1904 | — | ✅ in Monday |
| 96 | Paul%0AMetcalf | 6152 | A-002479 | [13753469855](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469855) | Lead | 1847 | — | — | ✅ in Monday |
| 97 | Patricia Burns | 1353 | A-000912 | [13753469894](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469894) | Enrolled | 1442, 1219 | 1404, 2433 | [13753556228](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753556228) | ✅ in Monday |
| 98 | Nadia Veronika | 1708 | A-001135 | [13753470017](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753470017) | Enrolled | 283, 225 | 1651, 1973, 1974 | [13753554368](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753554368) | ✅ in Monday |
| 99 | Maha Zahir | 1981 | A-001328 | [13753470037](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753470037) | Enrolled | 524 | 1938, 1939 | [13753537038](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753537038) | ✅ in Monday |
| 100 | Molly de Marcellus | 848 | A-000594 | [13753470742](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753470742) | Dead | 416 | 898, 1771, 2263 | [13753575421](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753575421) | ✅ in Monday |
| 101 | Deanna Simon | 1813 | A-001198 | [13753470776](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753470776) | Enrolled | 336 | 1712 | [13753554162](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753554162) | ✅ in Monday |
| 102 | Irene Nam | 5274 | A-001665 | [13753471050](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753471050) | Aged Prospect | 909 | 2247 | — | ✅ in Monday |
| 103 | Katie Feldman | 1921 | A-001277 | [13753471094](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753471094) | Enrolled | 470 | 1874, 2240 | [13753558729](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753558729) | ✅ in Monday |
| 104 | Jennifer Hunt | 2053 | A-001386 | [13753476434](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753476434) | Dead | 593 | 2009, 2265 | — | ✅ in Monday |
| 105 | Eric Weber | 1840 | A-001220 | [13753476463](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753476463) | Enrolled | 364 | 1737, 2021, 2119 | [13753579142](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753579142) | ✅ in Monday |
| 106 | Family unknown – Pipeline 1056 | (Pipelines 1056) | A-001589 | [13753476635](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753476635) | Needs Review | 1056 | — | — | ✅ in Monday |
| 107 | Jacob Krawitz | 5629 | A-001996 | [13753478648](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753478648) | Enrolled | 1472, 1404, 1289 | 2459, 2635 | [13753575836](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753575836) | ✅ in Monday |
| 108 | Norma Verona | 6138 | A-002466 | [13753479464](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753479464) | Inquiry Completed | 1835 | 2765 | — | ✅ in Monday |
| 109 | Family unknown – Pipeline 1567 | (Pipelines 1567) | A-002510 | [13753486508](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753486508) | Needs Review | 1567 | — | — | ✅ in Monday |
| 110 | Family unknown – Alba Alba | (Students 1411) | A-002507 | [13753486532](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753486532) | Needs Review | 1411 | 1411 | — | ✅ in Monday |
| 111 | Tonya Singer | 225 | A-000039 | [13753486884](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753486884) | Enrolled | — | 158, 159 | [13753605308](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753605308) | ✅ in Monday |
| 112 | Family unknown – Alexander Reed | (Students 761) | A-000617 | [13753487775](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753487775) | Needs Review | 761 | 761 | — | ✅ in Monday |
| 113 | Davey McIntosh | 5122 | A-000004 | [13764019363](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764019363) | Enrolled | — | 533 | [13764018228](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764018228) | ✅ in Monday |
| 114 | Dawn Lurie | 412 | A-000001 | [13764025290](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764025290) | Enrolled | — | 476 | [13764012728](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764012728) | ✅ in Monday |
| 115 | Jonathan VandeVusse | 5130 | A-000002 | [13764025292](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764025292) | Enrolled | — | 651 | [13764017591](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764017591) | ✅ in Monday |
| 116 | Carol Hunt | 415 | A-000003 | [13764029139](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764029139) | Enrolled | — | 479 | [13764012271](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764012271) | ✅ in Monday |
| 117 | Dirk Suringa | 5181 | A-000006 | [13764029271](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764029271) | Enrolled | — | 641 | [13764012633](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764012633) | ✅ in Monday |
| 118 | Joe Craven | 5058 | A-000005 | [13764029668](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764029668) | Enrolled | — | 397, 398 | [13763990745](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13763990745) | ✅ in Monday |
| 119 | Edward Roach | 4028 | A-000010 | [13764037337](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764037337) | Enrolled | — | 598 | [13764031863](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764031863) | ✅ in Monday |
| 120 | Melissa Allen | 4917 | A-000007 | [13764037355](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764037355) | Enrolled | — | 332 | [13764017844](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764017844) | ✅ in Monday |
| 121 | David Sattler | 5184 | A-000009 | [13764038032](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764038032) | Enrolled | — | 613 | [13764031858](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764031858) | ✅ in Monday |
| 122 | Bill Blake | 5109 | A-000008 | [13764038275](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764038275) | Enrolled | — | 746 | [13764012503](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764012503) | ✅ in Monday |

## B2. All PREVIOUS Monday item IDs (449)

| # | Board | Ontraport record | Monday item | Name | Group | Errors logged | What to do |
|---|---|---|---|---|---|---|---|
| 1 | Leads Pipeline | Contacts 5515 | [13753148662](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753148662) | Abdul Hameed | Aged Prospect | none | nothing |
| 2 | Leads Pipeline | Contacts 4029 | [13753148972](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753148972) | Dolores Boda | Enrolled | none | nothing |
| 3 | Leads Pipeline | Contacts 8 | [13753154655](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753154655) | Susan Dimock | Dead | none | nothing |
| 4 | Leads Pipeline | Contacts 1826 | [13753170724](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753170724) | Kathleen Wiederman | Dead | none | nothing |
| 5 | Leads Pipeline | Contacts 2 | [13753170731](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753170731) | Mary Sue Dahill | Enrolled | none | nothing |
| 6 | Leads Pipeline | Contacts 1825 | [13753175455](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753175455) | Cathy Fang | Dead | none | nothing |
| 7 | Leads Pipeline | Contacts 1838 | [13753180869](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753180869) | Mary Brown | Dead | none | nothing |
| 8 | Leads Pipeline | Contacts 37 | [13753181076](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753181076) | Lauren Lemay | Enrolled | none | nothing |
| 9 | Leads Pipeline | Contacts 18 | [13753183716](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753183716) | Marie Gauthiez | Dead | none | nothing |
| 10 | Leads Pipeline | Contacts 6167 | [13753200389](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753200389) | Alycia Kiley | Results Meeting Scheduled | none | nothing |
| 11 | Leads Pipeline | Contacts 36 | [13753422233](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753422233) | KD Brar | Dead | none | nothing |
| 12 | Leads Pipeline | Contacts 5360 | [13753429843](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753429843) | Jessica Kahn | Enrolled | none | nothing |
| 13 | Leads Pipeline | Contacts 51 | [13753430167](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753430167) | Catherine Hood | Enrolled | none | nothing |
| 14 | Leads Pipeline | Contacts 6139 | [13753432337](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753432337) | Jinha Park | Inquiry Completed | none | nothing |
| 15 | Leads Pipeline | Contacts 777 | [13753432777](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753432777) | Massie Soltani | Enrolled | NOTES_NOT_SPLIT 1 | nothing |
| 16 | Leads Pipeline | Contacts 1523 | [13753433186](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753433186) | Raha Rahebi | Aged Prospect | none | nothing |
| 17 | Leads Pipeline | Contacts 1755 | [13753433252](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753433252) | Sahar Aletharari | Aged Prospect | none | nothing |
| 18 | Leads Pipeline | Contacts 6156 | [13753433287](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753433287) | Aditya Kadiyala | Evaluation Scheduled | none | nothing |
| 19 | Leads Pipeline | Contacts 1134 | [13753433308](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753433308) | Anne Dailey | Enrolled | none | nothing |
| 20 | Leads Pipeline | Contacts 52 | [13753433310](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753433310) | Maritsa Bailey | Enrolled | none | nothing |
| 21 | Leads Pipeline | Contacts 23 | [13753433713](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753433713) | Bruce Abt | Dead | none | nothing |
| 22 | Leads Pipeline | Contacts 6155 | [13753434166](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753434166) | Kum Weklar | Lead | none | nothing |
| 23 | Leads Pipeline | Contacts 1754 | [13753434266](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753434266) | Marisa Fenn | Maybe Later | none | nothing |
| 24 | Leads Pipeline | Contacts 5307 | [13753434706](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753434706) | Kristin Murphy | Enrolled | none | nothing |
| 25 | Leads Pipeline | Contacts 1837 | [13753435147](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753435147) | Jakia Khan | Aged Prospect | none | nothing |
| 26 | Leads Pipeline | Contacts 5663 | [13753435205](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753435205) | Amy Rowe | Enrolled | none | nothing |
| 27 | Leads Pipeline | Contacts 50 | [13753435208](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753435208) | Smita Amin | Enrolled | none | nothing |
| 28 | Leads Pipeline | Contacts 613 | [13753435379](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753435379) | Evelyn Carhuaricra | Maybe Later | none | nothing |
| 29 | Leads Pipeline | Contacts 1154 | [13753435380](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753435380) | Janise Nichols | Maybe Later | none | nothing |
| 30 | Leads Pipeline | Contacts 9 | [13753435543](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753435543) | Kelly Overman | Dead | none | nothing |
| 31 | Leads Pipeline | Contacts 40 | [13753435851](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753435851) | Anh Finnerty | Aged Prospect | none | nothing |
| 32 | Leads Pipeline | Contacts 5005 | [13753435885](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753435885) | Megan Patrick | Dead | none | nothing |
| 33 | Leads Pipeline | Contacts 5536 | [13753436269](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753436269) | Kaveeta Vasisht | Aged Prospect | none | nothing |
| 34 | Leads Pipeline | Contacts 5334 | [13753440288](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753440288) | Ritchtest 08112023 | Aged Prospect | none | nothing |
| 35 | Leads Pipeline | Contacts 1058 | [13753442629](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753442629) | Sheena Patel | Aged Prospect | none | nothing |
| 36 | Leads Pipeline | Contacts 405 | [13753442929](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753442929) | Glenda Flores | Enrolled | CONFLICT 2 · NOTES_NOT_SPLIT 1 | Contacts and Pipelines/Students disagree → Contacts value kept; check |
| 37 | Leads Pipeline | Contacts 22 | [13753443014](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443014) | Mrinal Oberoi | Aged Prospect | none | nothing |
| 38 | Leads Pipeline | Contacts 31 | [13753443144](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443144) | Rebekah Johnson | Dead | none | nothing |
| 39 | Leads Pipeline | Contacts 20 | [13753443150](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443150) | Suzanne May | Enrolled | none | nothing |
| 40 | Leads Pipeline | Contacts 5284 | [13753443288](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443288) | testparent new | Aged Prospect | none | nothing |
| 41 | Leads Pipeline | Contacts 6165 | [13753443299](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443299) | Joe Snyder | Evaluation Scheduled | none | nothing |
| 42 | Leads Pipeline | Contacts 62 | [13753443712](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443712) | Kelly Brickley | Enrolled | none | nothing |
| 43 | Leads Pipeline | Contacts 1522 | [13753443765](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443765) | Earl Pinto | Aged Prospect | NOTES_NOT_SPLIT 1 | nothing |
| 44 | Leads Pipeline | Contacts 433 | [13753443786](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443786) | Melanie Karageorgos (Donaldson) | Dead | none | nothing |
| 45 | Leads Pipeline | Contacts 1681 | [13753443849](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443849) | Emily Foster | Enrolled | NOTES_NOT_SPLIT 1 | nothing |
| 46 | Leads Pipeline | Contacts 1938 | [13753443951](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753443951) | Jaycee Chang | Event Visitor | none | nothing |
| 47 | Leads Pipeline | Contacts 6150 | [13753444068](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753444068) | Fatima | Lead | none | nothing |
| 48 | Leads Pipeline | Contacts 6158 | [13753444072](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753444072) | Karim Fadel | Results Meeting Scheduled | none | nothing |
| 49 | Leads Pipeline | Pipelines 1065 | [13753446600](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753446600) | Family unknown – Pipeline 1065 | Needs Review | NO_FAMILY_MATCH 1 | no family found → Needs Review; match it to a family |
| 50 | Leads Pipeline | Contacts 5503 | [13753447272](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753447272) | Elizabeth Boehm | Maybe Later | CONFLICT 1 | Contacts and Pipelines/Students disagree → Contacts value kept; check |
| 51 | Leads Pipeline | Students 758 | [13753447295](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753447295) | Family unknown – Jinlei Lin | Needs Review | none | nothing |
| 52 | Leads Pipeline | Contacts 1781 | [13753447307](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753447307) | Erwin Deininger | Enrolled | none | nothing |
| 53 | Leads Pipeline | Students 759 | [13753447310](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753447310) | Family unknown – Christian Herald | Needs Review | none | nothing |
| 54 | Leads Pipeline | Contacts 60 | [13753447805](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753447805) | Reena Borwankar | Enrolled | none | nothing |
| 55 | Leads Pipeline | Contacts 1701 | [13753447808](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753447808) | Antonia Menezes | Dead | none | nothing |
| 56 | Leads Pipeline | Students 1499 | [13753448054](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753448054) | Family unknown – Student 1499 | Needs Review | none | nothing |
| 57 | Leads Pipeline | Contacts 14 | [13753452381](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753452381) | Kim Rosenthal | Dead | none | nothing |
| 58 | Leads Pipeline | Contacts 58 | [13753452596](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753452596) | Alisa Blum | Enrolled | none | nothing |
| 59 | Leads Pipeline | Contacts 6166 | [13753452685](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753452685) | Greg Salvaggio | Evaluation Scheduled | none | nothing |
| 60 | Leads Pipeline | Contacts 6145 | [13753452880](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753452880) | Heesung Lee | Results Meeting Completed – Decision Pending | none | nothing |
| 61 | Leads Pipeline | Contacts 6149 | [13753452932](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753452932) | Julie Kim | Lead | none | nothing |
| 62 | Leads Pipeline | Contacts 29 | [13753453033](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753453033) | Francesca OReilly | Enrolled | NOTES_NOT_SPLIT 1 | nothing |
| 63 | Leads Pipeline | Contacts 6151 | [13753453084](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753453084) | Zhongrui Deng | Results Meeting Completed – Decision Pending | CONFLICT 1 | Contacts and Pipelines/Students disagree → Contacts value kept; check |
| 64 | Leads Pipeline | Contacts 56 | [13753453154](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753453154) | Catherine Blakley | Enrolled | none | nothing |
| 65 | Leads Pipeline | Contacts 785 | [13753453198](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753453198) | Dan Gao | Enrolled | NOTES_NOT_SPLIT 1 | nothing |
| 66 | Leads Pipeline | Contacts 1946 | [13753453228](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753453228) | Sami Sadiq | Event Visitor | none | nothing |
| 67 | Leads Pipeline | Contacts 1836 | [13753453436](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753453436) | Corina Alvarez | Maybe Later | none | nothing |
| 68 | Leads Pipeline | Contacts 6147 | [13753453527](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753453527) | Lauren Leppert | Results Meeting Completed – Decision Pending | CONFLICT 1 | Contacts and Pipelines/Students disagree → Contacts value kept; check |
| 69 | Leads Pipeline | Contacts 1910 | [13753453551](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753453551) | Johne Mitchell | Enrolled | UNKNOWN_VALUE 5 | value not a label → in Legacy Note; Bilal decides the label |
| 70 | Leads Pipeline | Contacts 1942 | [13753454281](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753454281) | Aubrey Vaughan | Event Visitor | none | nothing |
| 71 | Leads Pipeline | Contacts 1758 | [13753464412](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753464412) | Timothy Morrison | Results Meeting Scheduled | NOTES_NOT_SPLIT 1 | nothing |
| 72 | Leads Pipeline | Contacts 220 | [13753464566](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753464566) | Claudine Rizk | Aged Prospect | none | nothing |
| 73 | Leads Pipeline | Contacts 49 | [13753464622](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753464622) | Rosa Gomez | Enrolled | none | nothing |
| 74 | Leads Pipeline | Contacts 6153 | [13753464697](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753464697) | Vanessa Buchko | Results Meeting Scheduled | CONFLICT 1 | Contacts and Pipelines/Students disagree → Contacts value kept; check |
| 75 | Leads Pipeline | Contacts 5408 | [13753464750](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753464750) | Monika McKenzie | Aged Prospect | none | nothing |
| 76 | Leads Pipeline | Contacts 6 | [13753464753](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753464753) | Chree Hansen | Dead | none | nothing |
| 77 | Leads Pipeline | Contacts 194 | [13753464971](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753464971) | Lauren Oursler | Enrolled | none | nothing |
| 78 | Leads Pipeline | Contacts 375 | [13753464974](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753464974) | Ester Flores | Dead | UNKNOWN_VALUE 3 | value not a label → in Legacy Note; Bilal decides the label |
| 79 | Leads Pipeline | Contacts 1941 | [13753465110](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753465110) | Linda Oatley | Event Visitor | none | nothing |
| 80 | Leads Pipeline | Contacts 1449 | [13753465153](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753465153) | Gregg Pane | Maybe Later | none | nothing |
| 81 | Leads Pipeline | Contacts 7 | [13753465812](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753465812) | Kristopher Campbell | Enrolled | none | nothing |
| 82 | Leads Pipeline | Contacts 1897 | [13753466568](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753466568) | Christie Garton | Enrolled | none | nothing |
| 83 | Leads Pipeline | Contacts 965 | [13753467508](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753467508) | Renata Raeder | Aged Prospect | none | nothing |
| 84 | Leads Pipeline | Contacts 63 | [13753468625](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753468625) | Josephine Bujnowski | Enrolled | none | nothing |
| 85 | Leads Pipeline | Contacts 6054 | [13753468762](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753468762) | Gwendolyn Nixon | Evaluation Scheduled | none | nothing |
| 86 | Leads Pipeline | Contacts 6171 | [13753468933](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753468933) | Tammy Holleman | Results Meeting Completed – Decision Pending | CONFLICT 2 | Contacts and Pipelines/Students disagree → Contacts value kept; check |
| 87 | Leads Pipeline | Contacts 6170 | [13753469153](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469153) | Lindsey Ohle | Evaluation Scheduled | none | nothing |
| 88 | Leads Pipeline | Contacts 1830 | [13753469170](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469170) | Alison Bennett | Aged Prospect | CONFLICT 1 | Contacts and Pipelines/Students disagree → Contacts value kept; check |
| 89 | Leads Pipeline | Contacts 6154 | [13753469254](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469254) | Kara Suthard | Results Meeting Completed – Decision Pending | none | nothing |
| 90 | Leads Pipeline | Contacts 3850 | [13753469383](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469383) | Parent of ritchde buggingapi test 2 | Dead | none | nothing |
| 91 | Leads Pipeline | Contacts 6168 | [13753469432](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469432) | Noman Hafez | Results Meeting Scheduled | CONFLICT 1 | Contacts and Pipelines/Students disagree → Contacts value kept; check |
| 92 | Leads Pipeline | Contacts 1944 | [13753469595](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469595) | Jennifer Fong | Event Visitor | none | nothing |
| 93 | Leads Pipeline | Contacts 1481 | [13753469642](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469642) | Amanda Sheckman | Enrolled | none | nothing |
| 94 | Leads Pipeline | Contacts 1554 | [13753469646](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469646) | Jennifer Yu | Enrolled | CONFLICT 2 | Contacts and Pipelines/Students disagree → Contacts value kept; check |
| 95 | Leads Pipeline | Contacts 1947 | [13753469803](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469803) | Carla Abba | Event Visitor | none | nothing |
| 96 | Leads Pipeline | Contacts 6152 | [13753469855](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469855) | Paul%0AMetcalf | Lead | none | nothing |
| 97 | Leads Pipeline | Contacts 1353 | [13753469894](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753469894) | Patricia Burns | Enrolled | none | nothing |
| 98 | Leads Pipeline | Contacts 1708 | [13753470017](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753470017) | Nadia Veronika | Enrolled | none | nothing |
| 99 | Leads Pipeline | Contacts 1981 | [13753470037](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753470037) | Maha Zahir | Enrolled | UNKNOWN_VALUE 3 | value not a label → in Legacy Note; Bilal decides the label |
| 100 | Leads Pipeline | Contacts 848 | [13753470742](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753470742) | Molly de Marcellus | Dead | none | nothing |
| 101 | Leads Pipeline | Contacts 1813 | [13753470776](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753470776) | Deanna Simon | Enrolled | none | nothing |
| 102 | Leads Pipeline | Contacts 5274 | [13753471050](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753471050) | Irene Nam | Aged Prospect | CONFLICT 1 | Contacts and Pipelines/Students disagree → Contacts value kept; check |
| 103 | Leads Pipeline | Contacts 1921 | [13753471094](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753471094) | Katie Feldman | Enrolled | none | nothing |
| 104 | Leads Pipeline | Contacts 2053 | [13753476434](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753476434) | Jennifer Hunt | Dead | UNKNOWN_VALUE 3 | value not a label → in Legacy Note; Bilal decides the label |
| 105 | Leads Pipeline | Contacts 1840 | [13753476463](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753476463) | Eric Weber | Enrolled | none | nothing |
| 106 | Leads Pipeline | Pipelines 1056 | [13753476635](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753476635) | Family unknown – Pipeline 1056 | Needs Review | NO_FAMILY_MATCH 1 | no family found → Needs Review; match it to a family |
| 107 | Leads Pipeline | Contacts 5629 | [13753478648](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753478648) | Jacob Krawitz | Enrolled | none | nothing |
| 108 | Leads Pipeline | Contacts 6138 | [13753479464](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753479464) | Norma Verona | Inquiry Completed | none | nothing |
| 109 | Leads Pipeline | Pipelines 1567 | [13753486508](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753486508) | Family unknown – Pipeline 1567 | Needs Review | NOTES_NOT_SPLIT 1 · NO_FAMILY_MATCH 1 | no family found → Needs Review; match it to a family |
| 110 | Leads Pipeline | Students 1411 | [13753486532](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753486532) | Family unknown – Alba Alba | Needs Review | none | nothing |
| 111 | Leads Pipeline | Contacts 225 | [13753486884](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753486884) | Tonya Singer | Enrolled | none | nothing |
| 112 | Leads Pipeline | Students 761 | [13753487775](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13753487775) | Family unknown – Alexander Reed | Needs Review | none | nothing |
| 113 | Leads Pipeline | Contacts 5122 | [13764019363](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764019363) | Davey McIntosh | Enrolled | none | nothing |
| 114 | Leads Pipeline | Contacts 412 | [13764025290](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764025290) | Dawn Lurie | Enrolled | none | nothing |
| 115 | Leads Pipeline | Contacts 5130 | [13764025292](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764025292) | Jonathan VandeVusse | Enrolled | none | nothing |
| 116 | Leads Pipeline | Contacts 415 | [13764029139](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764029139) | Carol Hunt | Enrolled | none | nothing |
| 117 | Leads Pipeline | Contacts 5181 | [13764029271](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764029271) | Dirk Suringa | Enrolled | none | nothing |
| 118 | Leads Pipeline | Contacts 5058 | [13764029668](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764029668) | Joe Craven | Enrolled | none | nothing |
| 119 | Leads Pipeline | Contacts 4028 | [13764037337](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764037337) | Edward Roach | Enrolled | none | nothing |
| 120 | Leads Pipeline | Contacts 4917 | [13764037355](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764037355) | Melissa Allen | Enrolled | none | nothing |
| 121 | Leads Pipeline | Contacts 5184 | [13764038032](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764038032) | David Sattler | Enrolled | none | nothing |
| 122 | Leads Pipeline | Contacts 5109 | [13764038275](https://tutoring-club-of-mclean-team.monday.com/boards/18443446995/pulses/13764038275) | Bill Blake | Enrolled | none | nothing |
| 123 | Leads Pipeline — Subitems | Students 2786 | [13753159173](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753159173) | Ryan Kiley | Subitems | none | nothing |
| 124 | Leads Pipeline — Subitems | Students 27 | [13753160134](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753160134) | Elizabeth Lemay | Subitems | none | nothing |
| 125 | Leads Pipeline — Subitems | Students 744 | [13753170244](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753170244) | Declan Dahill | Subitems | none | nothing |
| 126 | Leads Pipeline — Subitems | Students 1727 | [13753172943](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753172943) | Anne Chen | Subitems | none | nothing |
| 127 | Leads Pipeline — Subitems | Students 1726 | [13753173184](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753173184) | Chris Chen | Subitems | none | nothing |
| 128 | Leads Pipeline — Subitems | Students 2787 | [13753176155](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753176155) | Drew Kiley | Subitems | none | nothing |
| 129 | Leads Pipeline — Subitems | Students 28 | [13753178990](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753178990) | Nicholas Lemay | Subitems | none | nothing |
| 130 | Leads Pipeline — Subitems | Students 1721 | [13753181114](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753181114) | Casey Dimock | Subitems | none | nothing |
| 131 | Leads Pipeline — Subitems | Students 74 | [13753185711](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753185711) | Alex Boda | Subitems | none | nothing |
| 132 | Leads Pipeline — Subitems | Students 29 | [13753186240](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753186240) | Joshua Lemay | Subitems | none | nothing |
| 133 | Leads Pipeline — Subitems | Students 11 | [13753215854](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753215854) | Alma Gauthiez | Subitems | none | nothing |
| 134 | Leads Pipeline — Subitems | Students 1534 | [13753440154](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753440154) | Aisla Pinto | Subitems | NOTES_NOT_SPLIT 1 | nothing |
| 135 | Leads Pipeline — Subitems | Students 2198 | [13753445693](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753445693) | Sama Aletharari | Subitems | none | nothing |
| 136 | Leads Pipeline — Subitems | Students 2408 | [13753445950](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753445950) | Meera Vasisht | Subitems | none | nothing |
| 137 | Leads Pipeline — Subitems | Students 1730 | [13753446051](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753446051) | Nubaid Khan | Subitems | none | nothing |
| 138 | Leads Pipeline — Subitems | Students 1505 | [13753446677](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753446677) | Gavan Nasr | Subitems | none | nothing |
| 139 | Leads Pipeline — Subitems | Students 1107 | [13753446786](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753446786) | Shailen Patel | Subitems | none | nothing |
| 140 | Leads Pipeline — Subitems | Students 2075 | [13753447361](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753447361) | Raina Pinto | Subitems | NOTES_NOT_SPLIT 1 | nothing |
| 141 | Leads Pipeline — Subitems | Students 2272 | [13753448286](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753448286) | Amelia Murphy | Subitems | none | nothing |
| 142 | Leads Pipeline — Subitems | Students 15 | [13753453251](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753453251) | Thomas Abt | Subitems | none | nothing |
| 143 | Leads Pipeline — Subitems | Students 2082 | [13753454048](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753454048) | ritchde buggingapi test 2 | Subitems | NOTES_NOT_SPLIT 1 | nothing |
| 144 | Leads Pipeline — Subitems | Students 2347 | [13753454199](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753454199) | Spencer McKenzie | Subitems | none | nothing |
| 145 | Leads Pipeline — Subitems | Students 31 | [13753465795](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753465795) | Jameson Finnerty | Subitems | none | nothing |
| 146 | Leads Pipeline — Subitems | Students 1692 | [13753466739](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753466739) | Sama Alsufraiji | Subitems | none | nothing |
| 147 | Leads Pipeline — Subitems | Students 2459 | [13753467541](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753467541) | Avery Krawitz | Subitems | NOTES_NOT_SPLIT 1 | nothing |
| 148 | Leads Pipeline — Subitems | Students 1523 | [13753467778](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753467778) | Ambar Flores | Subitems | NOTES_NOT_SPLIT 1 | nothing |
| 149 | Leads Pipeline — Subitems | Students 50 | [13753468239](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753468239) | Colin Blakley | Subitems | none | nothing |
| 150 | Leads Pipeline — Subitems | Students 1183 | [13753468291](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753468291) | Katie Dailey | Subitems | none | nothing |
| 151 | Leads Pipeline — Subitems | Students 497 | [13753470111](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753470111) | Manoli Karageorgos | Subitems | none | nothing |
| 152 | Leads Pipeline — Subitems | Students 2092 | [13753470319](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753470319) | child name | Subitems | NOTES_NOT_SPLIT 1 | nothing |
| 153 | Leads Pipeline — Subitems | Students 2428 | [13753471018](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753471018) | Adam Nasr | Subitems | none | nothing |
| 154 | Leads Pipeline — Subitems | Students 2475 | [13753471876](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753471876) | Nadia Rowe | Subitems | STAGE_FALLBACK 1 | Student Stage by fallback rule → check |
| 155 | Leads Pipeline — Subitems | Students 1404 | [13753476477](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753476477) | Sabrina Burns | Subitems | NOTES_NOT_SPLIT 1 · STAGE_FALLBACK 1 | Student Stage by fallback rule → check |
| 156 | Leads Pipeline — Subitems | Students 66 | [13753476511](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753476511) | Cy Alba | Subitems | none | nothing |
| 157 | Leads Pipeline — Subitems | Students 1490 | [13753477348](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753477348) | Maisy Sheckman | Subitems | none | nothing |
| 158 | Leads Pipeline — Subitems | Students 2467 | [13753478034](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753478034) | Norah Sheckman | Subitems | none | nothing |
| 159 | Leads Pipeline — Subitems | Students 2433 | [13753478267](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753478267) | Cassandra Burns | Subitems | NOTES_NOT_SPLIT 1 | nothing |
| 160 | Leads Pipeline — Subitems | Students 12 | [13753478405](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753478405) | Beatrice Alba | Subitems | none | nothing |
| 161 | Leads Pipeline — Subitems | Students 14 | [13753478746](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753478746) | Zara Oberoi | Subitems | none | nothing |
| 162 | Leads Pipeline — Subitems | Students 1278 | [13753479271](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753479271) | Peyton Hansen | Subitems | none | nothing |
| 163 | Leads Pipeline — Subitems | Students 3 | [13753479426](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753479426) | Payton Hansen | Subitems | none | nothing |
| 164 | Leads Pipeline — Subitems | Students 21 | [13753479869](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753479869) | Trevor Johnson | Subitems | none | nothing |
| 165 | Leads Pipeline — Subitems | Students 1393 | [13753480044](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753480044) | Lauren Rosenthal | Subitems | none | nothing |
| 166 | Leads Pipeline — Subitems | Students 469 | [13753480134](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753480134) | Josephine Herrera | Subitems | NOTES_NOT_SPLIT 1 · STAGE_FALLBACK 1 | Student Stage by fallback rule → check |
| 167 | Leads Pipeline — Subitems | Students 2645 | [13753480143](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753480143) | Maxwell McKenzie | Subitems | none | nothing |
| 168 | Leads Pipeline — Subitems | Students 1729 | [13753481863](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753481863) | Nicky Souza | Subitems | NOTES_NOT_SPLIT 1 | nothing |
| 169 | Leads Pipeline — Subitems | Students 1900 | [13753485204](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753485204) | Rowan Oatley | Subitems | none | nothing |
| 170 | Leads Pipeline — Subitems | Students 2783 | [13753485995](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753485995) | Summer Snyder | Subitems | none | nothing |
| 171 | Leads Pipeline — Subitems | Students 1902 | [13753486111](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753486111) | Lucas Fong | Subitems | none | nothing |
| 172 | Leads Pipeline — Subitems | Students 153 | [13753486710](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753486710) | Laya Rizk | Subitems | none | nothing |
| 173 | Leads Pipeline — Subitems | Students 2271 | [13753486888](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753486888) | Alex Murphy | Subitems | none | nothing |
| 174 | Leads Pipeline — Subitems | Students 2197 | [13753486933](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753486933) | Alhassan Aletharari | Subitems | none | nothing |
| 175 | Leads Pipeline — Subitems | Students 834 | [13753486978](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753486978) | Cyrus Soltani | Subitems | none | nothing |
| 176 | Leads Pipeline — Subitems | Students 19 | [13753487039](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753487039) | Robert O'Reilly | Subitems | none | nothing |
| 177 | Leads Pipeline — Subitems | Students 41 | [13753487130](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753487130) | Sophia Acosta | Subitems | none | nothing |
| 178 | Leads Pipeline — Subitems | Students 842 | [13753487188](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753487188) | Lucas Wang | Subitems | NO_STUDENT_DB 1 · STAGE_FALLBACK 1 | Student Stage by fallback rule → check |
| 179 | Leads Pipeline — Subitems | Students 44 | [13753487987](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753487987) | Tejas Amin | Subitems | none | nothing |
| 180 | Leads Pipeline — Subitems | Students 336 | [13753487994](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753487994) | Rohan Amin | Subitems | none | nothing |
| 181 | Leads Pipeline — Subitems | Students 2635 | [13753488187](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753488187) | Sophie Krawitz | Subitems | none | nothing |
| 182 | Leads Pipeline — Subitems | Students 2636 | [13753488309](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753488309) | John Rowe | Subitems | none | nothing |
| 183 | Leads Pipeline — Subitems | Students 1867 | [13753490803](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753490803) | Avalon Bennett | Subitems | NO_STUDENT_DB 1 | nothing |
| 184 | Leads Pipeline — Subitems | Students 1732 | [13753491066](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753491066) | Scarlett Bennett | Subitems | none | nothing |
| 185 | Leads Pipeline — Subitems | Students 1703 | [13753491794](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753491794) | Lauren Gurch | Subitems | CONFLICT 1 | Contacts and Pipelines/Students disagree → Contacts value kept; check |
| 186 | Leads Pipeline — Subitems | Students 25 | [13753492126](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753492126) | Serene Brar | Subitems | none | nothing |
| 187 | Leads Pipeline — Subitems | Students 1631 | [13753492402](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753492402) | Henry Foster | Subitems | NOTES_NOT_SPLIT 1 | nothing |
| 188 | Leads Pipeline — Subitems | Students 2339 | [13753492535](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753492535) | Koen Yu | Subitems | none | nothing |
| 189 | Leads Pipeline — Subitems | Students 439 | [13753500751](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753500751) | Warren Flores | Subitems | NOTES_NOT_SPLIT 1 | nothing |
| 190 | Leads Pipeline — Subitems | Students 1691 | [13753501127](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753501127) | McKenna Nichols | Subitems | CONFLICT 1 | Contacts and Pipelines/Students disagree → Contacts value kept; check |
| 191 | Leads Pipeline — Subitems | Students 1737 | [13753501543](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753501543) | Elayna Weber | Subitems | none | nothing |
| 192 | Leads Pipeline — Subitems | Students 127 | [13753501619](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753501619) | Josue Jimenez | Subitems | none | nothing |
| 193 | Leads Pipeline — Subitems | Students 60 | [13753501650](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753501650) | Nora Campbell | Subitems | none | nothing |
| 194 | Leads Pipeline — Subitems | Students 2771 | [13753502171](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753502171) | Jiyoo Lee | Subitems | none | nothing |
| 195 | Leads Pipeline — Subitems | Students 2247 | [13753502309](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753502309) | Mason Nam | Subitems | STAGE_FALLBACK 1 | Student Stage by fallback rule → check |
| 196 | Leads Pipeline — Subitems | Students 2779 | [13753502440](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753502440) | Jason Deng | Subitems | none | nothing |
| 197 | Leads Pipeline — Subitems | Students 76 | [13753502457](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753502457) | Maya Borwankar | Subitems | none | nothing |
| 198 | Leads Pipeline — Subitems | Students 2527 | [13753502804](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753502804) | Enzo Wang | Subitems | none | nothing |
| 199 | Leads Pipeline — Subitems | Students 1517 | [13753503824](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753503824) | Sarah Soltani | Subitems | NO_STUDENT_DB 1 · STAGE_FALLBACK 1 | Student Stage by fallback rule → check |
| 200 | Leads Pipeline — Subitems | Students 1506 | [13753504199](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753504199) | Keenan Yu | Subitems | none | nothing |
| 201 | Leads Pipeline — Subitems | Students 4 | [13753505046](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753505046) | Liam Campbell | Subitems | none | nothing |
| 202 | Leads Pipeline — Subitems | Students 1690 | [13753505366](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753505366) | Addison Nichols | Subitems | none | nothing |
| 203 | Leads Pipeline — Subitems | Students 1710 | [13753505823](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753505823) | Henrik Deininger | Subitems | none | nothing |
| 204 | Leads Pipeline — Subitems | Students 2788 | [13753505948](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753505948) | Tahmeem Hafez | Subitems | none | nothing |
| 205 | Leads Pipeline — Subitems | Students 2119 | [13753506183](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753506183) | Elizabeth Weber | Subitems | **COLUMN_MISMATCH 1** | shifted columns: School District holds a Marketing source → fix in Monday later (correct value is in the Legacy Note) |
| 206 | Leads Pipeline — Subitems | Students 5 | [13753506711](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753506711) | Max Overman | Subitems | none | nothing |
| 207 | Leads Pipeline — Subitems | Students 1899 | [13753506995](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753506995) | Connor Vaughan | Subitems | none | nothing |
| 208 | Leads Pipeline — Subitems | Students 26 | [13753507245](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753507245) | Dylan Brar | Subitems | none | nothing |
| 209 | Leads Pipeline — Subitems | Students 1974 | [13753507735](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753507735) | Emerson Karimi | Subitems | none | nothing |
| 210 | Leads Pipeline — Subitems | Students 778 | [13753507991](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753507991) | Anne Brickley | Subitems | none | nothing |
| 211 | Leads Pipeline — Subitems | Students 56 | [13753508230](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753508230) | Caroline Brickley | Subitems | none | nothing |
| 212 | Leads Pipeline — Subitems | Students 51 | [13753508718](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753508718) | Caroline Blakley | Subitems | none | nothing |
| 213 | Leads Pipeline — Subitems | Students 46 | [13753508774](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753508774) | Blaise Bailey | Subitems | none | nothing |
| 214 | Leads Pipeline — Subitems | Students 52 | [13753509518](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753509518) | Oliver Blum | Subitems | none | nothing |
| 215 | Leads Pipeline — Subitems | Students 2634 | [13753510713](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753510713) | Andrew Foster | Subitems | none | nothing |
| 216 | Leads Pipeline — Subitems | Students 2768 | [13753510852](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753510852) | Susanna Foster | Subitems | none | nothing |
| 217 | Leads Pipeline — Subitems | Students 1651 | [13753510929](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753510929) | Tiago Karimi | Subitems | none | nothing |
| 218 | Leads Pipeline — Subitems | Students 1973 | [13753510930](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753510930) | Inez Karimi | Subitems | none | nothing |
| 219 | Leads Pipeline — Subitems | Students 2785 | [13753510948](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753510948) | Jackson Salvaggio | Subitems | none | nothing |
| 220 | Leads Pipeline — Subitems | Students 1896 | [13753510950](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753510950) | Chloe Denolf | Subitems | none | nothing |
| 221 | Leads Pipeline — Subitems | Students 2690 | [13753511009](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753511009) | Matilda Nixon | Subitems | none | nothing |
| 222 | Leads Pipeline — Subitems | Students 2765 | [13753511073](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753511073) | Andrea Warren | Subitems | none | nothing |
| 223 | Leads Pipeline — Subitems | Students 1983 | [13753511142](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753511142) | Noah Zambrana | Subitems | none | nothing |
| 224 | Leads Pipeline — Subitems | Students 2391 | [13753511673](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753511673) | Isabella Boehm | Subitems | none | nothing |
| 225 | Leads Pipeline — Subitems | Students 1904 | [13753512078](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753512078) | Lani Abba | Subitems | none | nothing |
| 226 | Leads Pipeline — Subitems | Students 2791 | [13753512202](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753512202) | Josephine Nixon | Subitems | none | nothing |
| 227 | Leads Pipeline — Subitems | Students 1939 | [13753512482](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753512482) | Judy Roshdy | Subitems | none | nothing |
| 228 | Leads Pipeline — Subitems | Students 1903 | [13753513318](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753513318) | Sadiq Sadiq | Subitems | none | nothing |
| 229 | Leads Pipeline — Subitems | Students 2767 | [13753513331](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753513331) | Ian Lee | Subitems | none | nothing |
| 230 | Leads Pipeline — Subitems | Students 78 | [13753513370](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753513370) | Alina Bujnowski | Subitems | none | nothing |
| 231 | Leads Pipeline — Subitems | Students 2789 | [13753513498](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753513498) | Landon Ohle | Subitems | none | nothing |
| 232 | Leads Pipeline — Subitems | Students 1671 | [13753513644](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753513644) | Kaiden Yu | Subitems | NO_STUDENT_DB 1 | nothing |
| 233 | Leads Pipeline — Subitems | Students 1299 | [13753513721](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753513721) | Jack Abba | Subitems | none | nothing |
| 234 | Leads Pipeline — Subitems | Students 2009 | [13753514158](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753514158) | Ivy O'Connor | Subitems | none | nothing |
| 235 | Leads Pipeline — Subitems | Students 1596 | [13753515169](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753515169) | Garrick Pane | Subitems | none | nothing |
| 236 | Leads Pipeline — Subitems | Students 2778 | [13753516106](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753516106) | Michael Deng | Subitems | none | nothing |
| 237 | Leads Pipeline — Subitems | Students 2775 | [13753518600](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753518600) | Maggie Buchko | Subitems | none | nothing |
| 238 | Leads Pipeline — Subitems | Students 1874 | [13753518935](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753518935) | Alexander Feldman | Subitems | none | nothing |
| 239 | Leads Pipeline — Subitems | Students 1855 | [13753519050](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753519050) | Christian Johnson | Subitems | none | nothing |
| 240 | Leads Pipeline — Subitems | Students 2021 | [13753519866](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753519866) | Evie Weber | Subitems | none | nothing |
| 241 | Leads Pipeline — Subitems | Students 1693 | [13753519984](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753519984) | Ian Fenn | Subitems | none | nothing |
| 242 | Leads Pipeline — Subitems | Students 1712 | [13753520043](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753520043) | Freja Simon | Subitems | none | nothing |
| 243 | Leads Pipeline — Subitems | Students 2240 | [13753520298](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753520298) | Benjamin Feldman | Subitems | none | nothing |
| 244 | Leads Pipeline — Subitems | Students 2776 | [13753520469](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753520469) | Victoria Suthard | Subitems | none | nothing |
| 245 | Leads Pipeline — Subitems | Students 1411 | [13753520517](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753520517) | Alba Alba | Subitems | NO_FAMILY_MATCH 1 | no family found → Needs Review; match it to a family |
| 246 | Leads Pipeline — Subitems | Students 2782 | [13753520636](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753520636) | Eesha Kadiyala | Subitems | none | nothing |
| 247 | Leads Pipeline — Subitems | Students 676 | [13753520971](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753520971) | Natalia Zambrana | Subitems | NOTES_NOT_SPLIT 1 | nothing |
| 248 | Leads Pipeline — Subitems | Students 1771 | [13753522536](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753522536) | Marie-Odette de Marcellus | Subitems | none | nothing |
| 249 | Leads Pipeline — Subitems | Students 2263 | [13753522537](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753522537) | Robert De Marcellus | Subitems | none | nothing |
| 250 | Leads Pipeline — Subitems | Students 1014 | [13753526758](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753526758) | William Raeder | Subitems | none | nothing |
| 251 | Leads Pipeline — Subitems | Students 2309 | [13753526791](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753526791) | Reese Kahn | Subitems | STAGE_FALLBACK 1 | Student Stage by fallback rule → check |
| 252 | Leads Pipeline — Subitems | Students 2307 | [13753527050](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753527050) | Kennedy Kahn | Subitems | none | nothing |
| 253 | Leads Pipeline — Subitems | Students 2790 | [13753527063](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753527063) | Jordan Holleman | Subitems | none | nothing |
| 254 | Leads Pipeline — Subitems | Students 2772 | [13753527078](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753527078) | Trey Leppert | Subitems | none | nothing |
| 255 | Leads Pipeline — Subitems | Students 45 | [13753527244](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753527244) | Lauren Bach | Subitems | none | nothing |
| 256 | Leads Pipeline — Subitems | Students 1378 | [13753527265](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753527265) | Valeria Jimenez | Subitems | none | nothing |
| 257 | Leads Pipeline — Subitems | Students 1833 | [13753528244](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753528244) | Georgia Thompson | Subitems | none | nothing |
| 258 | Leads Pipeline — Subitems | Students 1938 | [13753528863](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753528863) | Ryan Zahir | Subitems | none | nothing |
| 259 | Leads Pipeline — Subitems | Students 1704 | [13753530669](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753530669) | Calvin Morrison | Subitems | NOTES_NOT_SPLIT 1 | nothing |
| 260 | Leads Pipeline — Subitems | Students 2781 | [13753530697](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753530697) | Mateo Fadel | Subitems | none | nothing |
| 261 | Leads Pipeline — Subitems | Students 440 | [13753530914](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753530914) | Melanie Flores | Subitems | none | nothing |
| 262 | Leads Pipeline — Subitems | Students 75 | [13753531133](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753531133) | Mira Borwankar | Subitems | none | nothing |
| 263 | Leads Pipeline — Subitems | Students 158 | [13753531879](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753531879) | Max Singer | Subitems | none | nothing |
| 264 | Leads Pipeline — Subitems | Students 159 | [13753532102](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753532102) | Chloe Singer | Subitems | none | nothing |
| 265 | Leads Pipeline — Subitems | Students 1992 | [13753532158](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753532158) | Charlotte Bach | Subitems | none | nothing |
| 266 | Leads Pipeline — Subitems | Students 758 | [13753532349](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753532349) | Jinlei Lin | Subitems | NO_FAMILY_MATCH 1 | no family found → Needs Review; match it to a family |
| 267 | Leads Pipeline — Subitems | Students 2265 | [13753535481](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753535481) | Liam O'Connor | Subitems | none | nothing |
| 268 | Leads Pipeline — Subitems | Students 1858 | [13753535849](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753535849) | Caden Johnson | Subitems | none | nothing |
| 269 | Leads Pipeline — Subitems | Students 1857 | [13753536284](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753536284) | Jaci Johnson | Subitems | none | nothing |
| 270 | Leads Pipeline — Subitems | Students 1856 | [13753540704](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753540704) | Caleb Johnson | Subitems | none | nothing |
| 271 | Leads Pipeline — Subitems | Students 759 | [13753540901](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753540901) | Christian Herald | Subitems | NO_FAMILY_MATCH 1 | no family found → Needs Review; match it to a family |
| 272 | Leads Pipeline — Subitems | Students 1648 | [13753540984](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753540984) | Ky Myburgh | Subitems | none | nothing |
| 273 | Leads Pipeline — Subitems | Students 1263 | [13753542070](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753542070) | Taylor Raeder | Subitems | none | nothing |
| 274 | Leads Pipeline — Subitems | Students 898 | [13753549541](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753549541) | Kathleen de Marcellus | Subitems | none | nothing |
| 275 | Leads Pipeline — Subitems | Students 2308 | [13753553578](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753553578) | Sloane Kahn | Subitems | none | nothing |
| 276 | Leads Pipeline — Subitems | Students 761 | [13753560160](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753560160) | Alexander Reed | Subitems | NO_FAMILY_MATCH 1 | no family found → Needs Review; match it to a family |
| 277 | Leads Pipeline — Subitems | Students 852 | [13753568960](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753568960) | Gregor Deininger | Subitems | none | nothing |
| 278 | Leads Pipeline — Subitems | Students 1499 | [13753569705](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753569705) | Student 1499 | Subitems | NO_FAMILY_MATCH 1 | no family found → Needs Review; match it to a family |
| 279 | Leads Pipeline — Subitems | Students 598 | [13763990738](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13763990738) | Connor Roach | Subitems | none | nothing |
| 280 | Leads Pipeline — Subitems | Students 332 | [13764018256](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13764018256) | Amanda Allen | Subitems | none | nothing |
| 281 | Leads Pipeline — Subitems | Students 641 | [13764020388](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13764020388) | John Suringa | Subitems | NOTES_NOT_SPLIT 1 | nothing |
| 282 | Leads Pipeline — Subitems | Students 613 | [13764026924](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13764026924) | Benjamin Sattler | Subitems | none | nothing |
| 283 | Leads Pipeline — Subitems | Students 398 | [13764029315](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13764029315) | Megan Craven | Subitems | none | nothing |
| 284 | Leads Pipeline — Subitems | Students 476 | [13764030230](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13764030230) | Sammy Houdaigui | Subitems | none | nothing |
| 285 | Leads Pipeline — Subitems | Students 651 | [13764030402](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13764030402) | Michael Paul VandeVusse | Subitems | none | nothing |
| 286 | Leads Pipeline — Subitems | Students 746 | [13764032718](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13764032718) | Georgia Blake | Subitems | none | nothing |
| 287 | Leads Pipeline — Subitems | Students 533 | [13764038465](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13764038465) | Davey McIntosh | Subitems | none | nothing |
| 288 | Leads Pipeline — Subitems | Students 479 | [13764039350](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13764039350) | Adam Hunt | Subitems | none | nothing |
| 289 | Leads Pipeline — Subitems | Students 397 | [13764051277](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13764051277) | Lauren Craven | Subitems | none | nothing |
| 290 | Student Database | Students 744 | [13753178201](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753178201) | Declan Dahill | Graduate | none | nothing |
| 291 | Student Database | Students 74 | [13753178994](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753178994) | Alex Boda | Inactive | none | nothing |
| 292 | Student Database | Students 29 | [13753195816](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753195816) | Joshua Lemay | Inactive | none | nothing |
| 293 | Student Database | Students 27 | [13753198777](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753198777) | Elizabeth Lemay | Inactive | none | nothing |
| 294 | Student Database | Students 28 | [13753205613](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753205613) | Nicholas Lemay | Inactive | none | nothing |
| 295 | Student Database | Students 31 | [13753505734](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753505734) | Jameson Finnerty | Inactive | none | nothing |
| 296 | Student Database | Students 1505 | [13753506218](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753506218) | Gavan Nasr | Inactive | none | nothing |
| 297 | Student Database | Students 2308 | [13753519452](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753519452) | Sloane Kahn | Inactive | none | nothing |
| 298 | Student Database | Students 2075 | [13753519485](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753519485) | Raina Pinto | Inactive | none | nothing |
| 299 | Student Database | Students 761 | [13753519960](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753519960) | Alexander Reed | Graduate | none | nothing |
| 300 | Student Database | Students 1523 | [13753521909](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753521909) | Ambar Flores | Active | none | nothing |
| 301 | Student Database | Students 336 | [13753521915](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753521915) | Rohan Amin | Inactive | none | nothing |
| 302 | Student Database | Students 1858 | [13753526965](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753526965) | Caden Johnson | Inactive | none | nothing |
| 303 | Student Database | Students 153 | [13753527209](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753527209) | Laya Rizk | Inactive | none | nothing |
| 304 | Student Database | Students 898 | [13753527225](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753527225) | Kathleen de Marcellus | Graduate | none | nothing |
| 305 | Student Database | Students 758 | [13753527455](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753527455) | Jinlei Lin | Graduate | none | nothing |
| 306 | Student Database | Students 76 | [13753528313](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753528313) | Maya Borwankar | Graduate | none | nothing |
| 307 | Student Database | Students 45 | [13753528417](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753528417) | Lauren Bach | Inactive | none | nothing |
| 308 | Student Database | Students 1710 | [13753528424](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753528424) | Henrik Deininger | Inactive | none | nothing |
| 309 | Student Database | Students 1992 | [13753528583](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753528583) | Charlotte Bach | Inactive | none | nothing |
| 310 | Student Database | Students 1631 | [13753529576](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753529576) | Henry Foster | Inactive | none | nothing |
| 311 | Student Database | Students 51 | [13753530360](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753530360) | Caroline Blakley | Inactive | none | nothing |
| 312 | Student Database | Students 1506 | [13753530487](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753530487) | Keenan Yu | Inactive | none | nothing |
| 313 | Student Database | Students 2119 | [13753531253](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753531253) | Elizabeth Weber | Inactive | UNKNOWN_VALUE 1 · **COLUMN_MISMATCH 1** | shifted columns: School District holds a Marketing source → fix in Monday later (correct value is in the Legacy Note) |
| 314 | Student Database | Students 158 | [13753531728](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753531728) | Max Singer | Inactive | none | nothing |
| 315 | Student Database | Students 2347 | [13753532353](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753532353) | Spencer McKenzie | Active | none | nothing |
| 316 | Student Database | Students 2433 | [13753535580](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753535580) | Cassandra Burns | Inactive | none | nothing |
| 317 | Student Database | Students 2459 | [13753535936](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753535936) | Avery Krawitz | Inactive | none | nothing |
| 318 | Student Database | Students 1857 | [13753537167](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753537167) | Jaci Johnson | Inactive | none | nothing |
| 319 | Student Database | Students 1939 | [13753538177](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753538177) | Judy Roshdy | Inactive | none | nothing |
| 320 | Student Database | Students 78 | [13753539242](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753539242) | Alina Bujnowski | Inactive | none | nothing |
| 321 | Student Database | Students 2635 | [13753539351](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753539351) | Sophie Krawitz | Inactive | none | nothing |
| 322 | Student Database | Students 50 | [13753539392](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753539392) | Colin Blakley | Inactive | none | nothing |
| 323 | Student Database | Students 778 | [13753539512](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753539512) | Anne Brickley | Graduate | none | nothing |
| 324 | Student Database | Students 2768 | [13753539521](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753539521) | Susanna Foster | Active | none | nothing |
| 325 | Student Database | Students 2527 | [13753539831](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753539831) | Enzo Wang | Active | none | nothing |
| 326 | Student Database | Students 2636 | [13753540109](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753540109) | John Rowe | Inactive | none | nothing |
| 327 | Student Database | Students 66 | [13753540249](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753540249) | Cy Alba | Active | none | nothing |
| 328 | Student Database | Students 4 | [13753540518](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753540518) | Liam Campbell | Inactive | none | nothing |
| 329 | Student Database | Students 46 | [13753540606](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753540606) | Blaise Bailey | Inactive | none | nothing |
| 330 | Student Database | Students 2307 | [13753540732](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753540732) | Kennedy Kahn | Inactive | none | nothing |
| 331 | Student Database | Students 159 | [13753540974](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753540974) | Chloe Singer | Inactive | none | nothing |
| 332 | Student Database | Students 759 | [13753541985](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753541985) | Christian Herald | Graduate | none | nothing |
| 333 | Student Database | Students 1874 | [13753542223](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753542223) | Alexander Feldman | Inactive | none | nothing |
| 334 | Student Database | Students 2339 | [13753544745](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753544745) | Koen Yu | Inactive | none | nothing |
| 335 | Student Database | Students 12 | [13753545038](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753545038) | Beatrice Alba | Active | none | nothing |
| 336 | Student Database | Students 2771 | [13753545262](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753545262) | Jiyoo Lee | Active | none | nothing |
| 337 | Student Database | Students 834 | [13753545335](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753545335) | Cyrus Soltani | Inactive | none | nothing |
| 338 | Student Database | Students 1651 | [13753545368](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753545368) | Tiago Karimi | Inactive | none | nothing |
| 339 | Student Database | Students 2779 | [13753545373](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753545373) | Jason Deng | Active | none | nothing |
| 340 | Student Database | Students 2645 | [13753545456](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753545456) | Maxwell McKenzie | Active | none | nothing |
| 341 | Student Database | Students 497 | [13753546608](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753546608) | Manoli Karageorgos | Inactive | none | nothing |
| 342 | Student Database | Students 2467 | [13753548769](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753548769) | Norah Sheckman | Inactive | none | nothing |
| 343 | Student Database | Students 19 | [13753549078](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753549078) | Robert O'Reilly | Inactive | none | nothing |
| 344 | Student Database | Students 2772 | [13753549277](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753549277) | Trey Leppert | Active | none | nothing |
| 345 | Student Database | Students 1855 | [13753549602](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753549602) | Christian Johnson | Inactive | none | nothing |
| 346 | Student Database | Students 1974 | [13753550497](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753550497) | Emerson Karimi | Inactive | none | nothing |
| 347 | Student Database | Students 52 | [13753550549](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753550549) | Oliver Blum | Inactive | none | nothing |
| 348 | Student Database | Students 2240 | [13753554794](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753554794) | Benjamin Feldman | Inactive | none | nothing |
| 349 | Student Database | Students 2634 | [13753558218](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753558218) | Andrew Foster | Active | none | nothing |
| 350 | Student Database | Students 1183 | [13753558372](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753558372) | Katie Dailey | Active | none | nothing |
| 351 | Student Database | Students 440 | [13753558667](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753558667) | Melanie Flores | Graduate | none | nothing |
| 352 | Student Database | Students 2778 | [13753563759](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753563759) | Michael Deng | Active | none | nothing |
| 353 | Student Database | Students 127 | [13753563765](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753563765) | Josue Jimenez | Inactive | none | nothing |
| 354 | Student Database | Students 1973 | [13753567271](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753567271) | Inez Karimi | Inactive | none | nothing |
| 355 | Student Database | Students 1704 | [13753567728](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753567728) | Calvin Morrison | Active | none | nothing |
| 356 | Student Database | Students 56 | [13753567891](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753567891) | Caroline Brickley | Graduate | none | nothing |
| 357 | Student Database | Students 1771 | [13753569150](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753569150) | Marie-Odette de Marcellus | Inactive | none | nothing |
| 358 | Student Database | Students 852 | [13753569302](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753569302) | Gregor Deininger | Inactive | none | nothing |
| 359 | Student Database | Students 1712 | [13753570540](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753570540) | Freja Simon | Inactive | none | nothing |
| 360 | Student Database | Students 44 | [13753572938](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753572938) | Tejas Amin | Inactive | none | nothing |
| 361 | Student Database | Students 1737 | [13753574929](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753574929) | Elayna Weber | Inactive | none | nothing |
| 362 | Student Database | Students 75 | [13753579176](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753579176) | Mira Borwankar | Inactive | none | nothing |
| 363 | Student Database | Students 2021 | [13753579658](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753579658) | Evie Weber | Inactive | none | nothing |
| 364 | Student Database | Students 60 | [13753582087](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753582087) | Nora Campbell | Inactive | none | nothing |
| 365 | Student Database | Students 41 | [13753582375](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753582375) | Sophia Acosta | Inactive | none | nothing |
| 366 | Student Database | Students 1833 | [13753585023](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753585023) | Georgia Thompson | Inactive | none | nothing |
| 367 | Student Database | Students 2781 | [13753600986](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753600986) | Mateo Fadel | Active | none | nothing |
| 368 | Student Database | Students 479 | [13764012627](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13764012627) | Adam Hunt | Graduate | none | nothing |
| 369 | Student Database | Students 397 | [13764012629](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13764012629) | Lauren Craven | Inactive | none | nothing |
| 370 | Student Database | Students 746 | [13764013359](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13764013359) | Georgia Blake | Graduate | none | nothing |
| 371 | Student Database | Students 332 | [13764014686](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13764014686) | Amanda Allen | Inactive | none | nothing |
| 372 | Student Database | Students 613 | [13764018824](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13764018824) | Benjamin Sattler | Graduate | none | nothing |
| 373 | Student Database | Students 476 | [13764027905](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13764027905) | Sammy Houdaigui | Graduate | none | nothing |
| 374 | Student Database | Students 651 | [13764027908](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13764027908) | Michael Paul VandeVusse | Inactive | none | nothing |
| 375 | Student Database | Students 598 | [13764035017](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13764035017) | Connor Roach | Graduate | none | nothing |
| 376 | Student Database | Students 533 | [13764035419](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13764035419) | Davey McIntosh | Graduate | none | nothing |
| 377 | Student Database | Students 398 | [13764035420](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13764035420) | Megan Craven | Graduate | none | nothing |
| 378 | Student Database | Students 641 | [13764035421](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13764035421) | John Suringa | Graduate | none | nothing |
| 379 | Family Database | Contacts 2 | [13753160951](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753160951) | Mary Sue Dahill | Inactive | none | nothing |
| 380 | Family Database | Contacts 4029 | [13753186129](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753186129) | Dolores Boda | Inactive | none | nothing |
| 381 | Family Database | Contacts 37 | [13753215906](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753215906) | Lauren Lemay | Inactive | none | nothing |
| 382 | Family Database | Contacts 20 | [13753528321](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753528321) | Suzanne May | Active | none | nothing |
| 383 | Family Database | Contacts 50 | [13753528324](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753528324) | Smita Amin | Inactive | none | nothing |
| 384 | Family Database | Contacts 5408 | [13753528473](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753528473) | Monika McKenzie | Active | none | nothing |
| 385 | Family Database | Contacts 49 | [13753528476](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753528476) | Rosa Gomez | Inactive | none | nothing |
| 386 | Family Database | Contacts 1523 | [13753531649](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753531649) | Raha Rahebi | Inactive | none | nothing |
| 387 | Family Database | Contacts 1522 | [13753531764](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753531764) | Earl Pinto | Inactive | none | nothing |
| 388 | Family Database | Contacts 220 | [13753531779](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753531779) | Claudine Rizk | Inactive | none | nothing |
| 389 | Family Database | Contacts 1554 | [13753536697](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753536697) | Jennifer Yu | Inactive | none | nothing |
| 390 | Family Database | Contacts 1981 | [13753537038](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753537038) | Maha Zahir | Inactive | none | nothing |
| 391 | Family Database | Contacts 405 | [13753537588](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753537588) | Glenda Flores | Active | none | nothing |
| 392 | Family Database | Contacts 1134 | [13753537782](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753537782) | Anne Dailey | Active | none | nothing |
| 393 | Family Database | Contacts 58 | [13753538493](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753538493) | Alisa Blum | Inactive | none | nothing |
| 394 | Family Database | Contacts 6147 | [13753541355](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753541355) | Lauren Leppert | Active | none | nothing |
| 395 | Family Database | Contacts 52 | [13753541903](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753541903) | Maritsa Bailey | Inactive | none | nothing |
| 396 | Family Database | Contacts 56 | [13753553333](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753553333) | Catherine Blakley | Inactive | none | nothing |
| 397 | Family Database | Contacts 1481 | [13753553593](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753553593) | Amanda Sheckman | Inactive | none | nothing |
| 398 | Family Database | Contacts 29 | [13753553613](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753553613) | Francesca OReilly | Inactive | none | nothing |
| 399 | Family Database | Contacts 433 | [13753553630](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753553630) | Melanie Karageorgos (Donaldson) | Inactive | none | nothing |
| 400 | Family Database | Contacts 60 | [13753553736](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753553736) | Reena Borwankar | Inactive | none | nothing |
| 401 | Family Database | Contacts 1813 | [13753554162](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753554162) | Deanna Simon | Inactive | none | nothing |
| 402 | Family Database | Contacts 5663 | [13753554365](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753554365) | Amy Rowe | Inactive | none | nothing |
| 403 | Family Database | Contacts 1708 | [13753554368](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753554368) | Nadia Veronika | Inactive | none | nothing |
| 404 | Family Database | Contacts 1758 | [13753555003](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753555003) | Timothy Morrison | Active | none | nothing |
| 405 | Family Database | Contacts 51 | [13753555006](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753555006) | Catherine Hood | Inactive | none | nothing |
| 406 | Family Database | Contacts 40 | [13753555541](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753555541) | Anh Finnerty | Inactive | none | nothing |
| 407 | Family Database | Contacts 6158 | [13753555797](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753555797) | Karim Fadel | Active | none | nothing |
| 408 | Family Database | Contacts 1353 | [13753556228](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753556228) | Patricia Burns | Inactive | none | nothing |
| 409 | Family Database | Contacts 62 | [13753556517](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753556517) | Kelly Brickley | Inactive | none | nothing |
| 410 | Family Database | Contacts 63 | [13753556548](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753556548) | Josephine Bujnowski | Inactive | none | nothing |
| 411 | Family Database | Contacts 1921 | [13753558729](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753558729) | Katie Feldman | Inactive | none | nothing |
| 412 | Family Database | Contacts 375 | [13753558902](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753558902) | Ester Flores | Inactive | none | nothing |
| 413 | Family Database | Contacts 1781 | [13753560074](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753560074) | Erwin Deininger | Inactive | none | nothing |
| 414 | Family Database | Contacts 777 | [13753575037](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753575037) | Massie Soltani | Inactive | none | nothing |
| 415 | Family Database | Contacts 848 | [13753575421](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753575421) | Molly de Marcellus | Inactive | none | nothing |
| 416 | Family Database | Contacts 5629 | [13753575836](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753575836) | Jacob Krawitz | Inactive | none | nothing |
| 417 | Family Database | Contacts 1910 | [13753575881](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753575881) | Johne Mitchell | Inactive | none | nothing |
| 418 | Family Database | Contacts 1840 | [13753579142](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753579142) | Eric Weber | Inactive | none | nothing |
| 419 | Family Database | Contacts 1681 | [13753579632](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753579632) | Emily Foster | Active | none | nothing |
| 420 | Family Database | Contacts 7 | [13753579638](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753579638) | Kristopher Campbell | Inactive | none | nothing |
| 421 | Family Database | Contacts 194 | [13753585426](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753585426) | Lauren Oursler | Inactive | none | nothing |
| 422 | Family Database | Contacts 5360 | [13753585823](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753585823) | Jessica Kahn | Inactive | none | nothing |
| 423 | Family Database | Contacts 6151 | [13753585855](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753585855) | Zhongrui Deng | Active | none | nothing |
| 424 | Family Database | Contacts 785 | [13753604931](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753604931) | Dan Gao | Active | none | nothing |
| 425 | Family Database | Contacts 225 | [13753605308](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753605308) | Tonya Singer | Inactive | none | nothing |
| 426 | Family Database | Contacts 1897 | [13753605433](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753605433) | Christie Garton | Inactive | none | nothing |
| 427 | Family Database | Contacts 6145 | [13753605470](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13753605470) | Heesung Lee | Active | none | nothing |
| 428 | Family Database | Contacts 5058 | [13763990745](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13763990745) | Joe Craven | Inactive | none | nothing |
| 429 | Family Database | Contacts 415 | [13764012271](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764012271) | Carol Hunt | Inactive | none | nothing |
| 430 | Family Database | Contacts 5109 | [13764012503](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764012503) | Bill Blake | Inactive | none | nothing |
| 431 | Family Database | Contacts 5181 | [13764012633](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764012633) | Dirk Suringa | Inactive | none | nothing |
| 432 | Family Database | Contacts 412 | [13764012728](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764012728) | Dawn Lurie | Inactive | none | nothing |
| 433 | Family Database | Contacts 5130 | [13764017591](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764017591) | Jonathan VandeVusse | Inactive | none | nothing |
| 434 | Family Database | Contacts 4917 | [13764017844](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764017844) | Melissa Allen | Inactive | none | nothing |
| 435 | Family Database | Contacts 5122 | [13764018228](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764018228) | Davey McIntosh | Inactive | none | nothing |
| 436 | Family Database | Contacts 5184 | [13764031858](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764031858) | David Sattler | Inactive | none | nothing |
| 437 | Family Database | Contacts 4028 | [13764031863](https://tutoring-club-of-mclean-team.monday.com/boards/18443447115/pulses/13764031863) | Edward Roach | Inactive | none | nothing |
| 438 | Test Scores | Students 75 | [13753559776](https://tutoring-club-of-mclean-team.monday.com/boards/18443447126/pulses/13753559776) | Mira Borwankar | Students | none | nothing |
| 439 | Test Scores | Students 842 | [13753575425](https://tutoring-club-of-mclean-team.monday.com/boards/18443447126/pulses/13753575425) | Lucas Wang | Students | none | nothing |
| 440 | Test Scores | Students 1710 | [13753576258](https://tutoring-club-of-mclean-team.monday.com/boards/18443447126/pulses/13753576258) | Henrik Deininger | Students | none | nothing |
| 441 | Test Scores | Students 1517 | [13753585255](https://tutoring-club-of-mclean-team.monday.com/boards/18443447126/pulses/13753585255) | Sarah Soltani | Students | none | nothing |
| 442 | Test Scores | Students 1992 | [13753586108](https://tutoring-club-of-mclean-team.monday.com/boards/18443447126/pulses/13753586108) | Charlotte Bach | Students | none | nothing |
| 443 | College Planning | Students 1517 | [13753531518](https://tutoring-club-of-mclean-team.monday.com/boards/18443447143/pulses/13753531518) | Sarah Soltani | Students | none | nothing |
| 444 | College Planning | Students 45 | [13753560079](https://tutoring-club-of-mclean-team.monday.com/boards/18443447143/pulses/13753560079) | Lauren Bach | Students | none | nothing |
| 445 | College Planning | Students 1867 | [13753570492](https://tutoring-club-of-mclean-team.monday.com/boards/18443447143/pulses/13753570492) | Avalon Bennett | Students | none | nothing |
| 446 | College Planning | Students 761 | [13753576060](https://tutoring-club-of-mclean-team.monday.com/boards/18443447143/pulses/13753576060) | Alexander Reed | Students | none | nothing |
| 447 | College Planning | Students 76 | [13753579000](https://tutoring-club-of-mclean-team.monday.com/boards/18443447143/pulses/13753579000) | Maya Borwankar | Students | none | nothing |
| 448 | College Planning | Students 1671 | [13753579627](https://tutoring-club-of-mclean-team.monday.com/boards/18443447143/pulses/13753579627) | Kaiden Yu | Students | none | nothing |
| 449 | College Planning | Students 842 | [13753585828](https://tutoring-club-of-mclean-team.monday.com/boards/18443447143/pulses/13753585828) | Lucas Wang | Students | none | nothing |

---

# PART C — Data mismatch: cells that hold another column's value

From `tools/schema_check.py` against the schema files in `.claude/schema/` (what each column may hold). At load these values are NOT put in the wrong Monday column: the column stays blank, the value goes to the Legacy Note and is logged UNKNOWN_VALUE with 'COLUMN_MISMATCH: value belongs to …'. Later the listed Monday items get the right values (development / testing phase: not changed yet).

| Record | Name | Column | Value in it | It is a | In Monday | Load |
|---|---|---|---|---|---|---|
| Students 2048 | Grace Kane | Grade Level | Washington-Liberty HS (Washington Lee HS, W&L HS) | School | [13762902541](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762902541) | NEW (16 test cases) |
| Students 2048 | Grace Kane | School Name | APS | School District | [13762902541](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762902541) | NEW (16 test cases) |
| Students 2048 | Grace Kane | School District | Referral (Friend) | Marketing source | [13762902541](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762902541) | NEW (16 test cases) |
| Students 2049 | Violet Zimmitti | Grade Level | Longfellow MS | School | [13762891125](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762891125) | NEW (16 test cases) |
| Students 2049 | Violet Zimmitti | School Name | FCPS | School District | [13762891125](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762891125) | NEW (16 test cases) |
| Students 2049 | Violet Zimmitti | School District | Online (Google) | Marketing source | [13762891125](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762891125) | NEW (16 test cases) |
| Students 2061 | Madeleine Beyer | School District | Referral (Word of Mouth) | Marketing source | [13762929877](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762929877) [13762912695](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13762912695) | NEW (16 test cases) |
| Students 2062 | Gillian Gantz | School District | Sibling of Current / Past Student | Marketing source | [13762932629](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762932629) [13762899321](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13762899321) | NEW (16 test cases) |
| Students 2068 | Talya Voit | Grade Level | Spring Hill ES | School | [13762907664](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762907664) | NEW (16 test cases) |
| Students 2068 | Talya Voit | School Name | FCPS | School District | [13762907664](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762907664) | NEW (16 test cases) |
| Students 2068 | Talya Voit | School District | Online (Google) | Marketing source | [13762907664](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762907664) | NEW (16 test cases) |
| Students 2069 | Carolina Ferguson | School Name | FCCPS | School District | [13762913450](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13762913450) | NEW (16 test cases) |
| Students 2119 | Elizabeth Weber | School District | Sibling of Current / Past Student | Marketing source | [13753506183](https://tutoring-club-of-mclean-team.monday.com/boards/18443447009/pulses/13753506183) [13753531253](https://tutoring-club-of-mclean-team.monday.com/boards/18443447047/pulses/13753531253) | PREVIOUS test load |
| Pipelines 703 |  | Web Inquiry - School | 10 | Grade Level | not loaded yet | — |
| Students 2053 | Charles Cross | Grade Level | Haycock ES | School | not loaded yet | — |
| Students 2053 | Charles Cross | School Name | FCPS | School District | not loaded yet | — |
| Students 2053 | Charles Cross | School District | Online (Google) | Marketing source | not loaded yet | — |
| Students 2055 | Nancy DeBaere | School District | Drive By / Walk-in | Marketing source | not loaded yet | — |
| Students 2056 | Garrett Young | School District | Referral (Friend) | Marketing source | not loaded yet | — |
| Students 2057 | Evelyn Soto | Grade Level | Falls Church HS | School | not loaded yet | — |
| Students 2057 | Evelyn Soto | School Name | FCPS | School District | not loaded yet | — |
| Students 2057 | Evelyn Soto | School District | Online (Google) | Marketing source | not loaded yet | — |
| Students 2058 | Valentina Rampoldi | Grade Level | Chesterbrook ES | School | not loaded yet | — |
| Students 2058 | Valentina Rampoldi | School Name | FCPS | School District | not loaded yet | — |
| Students 2058 | Valentina Rampoldi | School District | Referral (Word of Mouth) | Marketing source | not loaded yet | — |
| Students 2059 | Maia Le | Grade Level | McLean HS | School | not loaded yet | — |
| Students 2059 | Maia Le | School Name | FCPS | School District | not loaded yet | — |
| Students 2059 | Maia Le | School District | Referral (Friend) | Marketing source | not loaded yet | — |
| Students 2063 | Dylan Reese | School District | Online (Google) | Marketing source | not loaded yet | — |
| Students 2067 | Wael Adam | Grade Level | Kent Gardens ES | School | not loaded yet | — |
| Students 2067 | Wael Adam | School Name | FCPS | School District | not loaded yet | — |
| Students 2067 | Wael Adam | School District | Online (Google) | Marketing source | not loaded yet | — |
| Students 2070 | Will Cody | Grade Level | McLean HS | School | not loaded yet | — |
| Students 2070 | Will Cody | School Name | FCPS | School District | not loaded yet | — |
| Students 2070 | Will Cody | School District | Referral (Word of Mouth) | Marketing source | not loaded yet | — |
| Students 2072 | Cecilia Sorto-Rivera | School District | School (Tutor/Resource List) | Marketing source | not loaded yet | — |
| Students 2076 | Michael Tarpley | School District | Referral (MONA) | Marketing source | not loaded yet | — |
| Students 2077 | George Alfato | Grade Level | Discovery ES | School | not loaded yet | — |
| Students 2077 | George Alfato | School Name | APS | School District | not loaded yet | — |
| Students 2077 | George Alfato | School District | Online (Google) | Marketing source | not loaded yet | — |
| Students 2078 | Olivia Reynolds | School District | Online (Google) | Marketing source | not loaded yet | — |
| Students 2083 | John Lea | School District | Drive By / Walk-in | Marketing source | not loaded yet | — |
| Students 2084 | Adelyn O'Leary | School District | Drive By / Walk-in | Marketing source | not loaded yet | — |
| Students 2085 | Lara Seymour | Grade Level | Beauvoir School (National Cathedral ES) | School | not loaded yet | — |
| Students 2085 | Lara Seymour | School Name | Private | School District | not loaded yet | — |
| Students 2085 | Lara Seymour | School District | Drive By / Walk-in | Marketing source | not loaded yet | — |
| Students 2086 | Atul Annavaram | Grade Level | McLean HS | School | not loaded yet | — |
| Students 2086 | Atul Annavaram | School Name | FCPS | School District | not loaded yet | — |
| Students 2087 | Elizabeth Dashefsky | Grade Level | Field School | School | not loaded yet | — |
| Students 2087 | Elizabeth Dashefsky | School Name | Private | School District | not loaded yet | — |
| Students 2089 | Rece Bowser | Grade Level | McLean HS | School | not loaded yet | — |
| Students 2089 | Rece Bowser | School Name | FCPS | School District | not loaded yet | — |
| Students 2089 | Rece Bowser | School District | Referral (Friend) | Marketing source | not loaded yet | — |

