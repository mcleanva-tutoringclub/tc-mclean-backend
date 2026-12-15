# Migrated items — run logs

One section per run, newest at the bottom. Written by the scripts (`core/runlog.py`); every issue row comes from `Data_Migration/output/migration_log.csv`.

## 12/10/2026 21:39:20 — test_cases.py --yes — data mismatch / rule-breaking cases

- Command: `python Data_Migration/tools/test_cases.py --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:39:23 · status: **ERROR: TypeError: dict() got multiple values for keyword argument 'PYTHONIOENCODING'**

## 12/10/2026 21:39:32 — migrate.py --reset --records Students:2049,Students:2068,Students:2048,Students:2069,Students:2061,Students:2062,Contacts:24,Contacts:3807,Contacts:6142,Contacts:1844,Contacts:5610,Students:1715,Students:2607,Pipelines:674 --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --reset --records Students:2049,Students:2068,Students:2048,Students:2069,Students:2061,Students:2062,Contacts:24,Contacts:3807,Contacts:6142,Contacts:1844,Contacts:5610,Students:1715,Students:2607,Pipelines:674 --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:39:57 · status: **OK**

Output:

```
Deleting 14 item(s) of 13 famil(ies) / 0 orphan(s) (subitems go with their Leads item).
Deleted; 18 item_map row(s) removed. Other items untouched.
```

## 12/10/2026 21:39:59 — migrate.py --records Students:2049,Students:2068,Students:2048,Students:2069,Students:2061,Students:2062,Contacts:24,Contacts:3807,Contacts:6142,Contacts:1844,Contacts:5610,Students:1715,Students:2607,Pipelines:674 --allow-missing-headers --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --records Students:2049,Students:2068,Students:2048,Students:2069,Students:2061,Students:2062,Contacts:24,Contacts:3807,Contacts:6142,Contacts:1844,Contacts:5610,Students:1715,Students:2607,Pipelines:674 --allow-missing-headers --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:41:48 · status: **OK**

Output:

```
⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers: Students: Application 1, Application 2, Application 3, Application 4, Application 5, Application 6, Application 7, Application 8, Application 9, Application 10
Plan: 13 Leads items · 13 subitems · 6 Student DB · 4 Family DB · 1 Test Scores · 1 College Planning
L1 Leads items done
L2 subitems done
L3 Student Database done
L4 Family Database done
L5 Test Scores / College Planning done
L6 links done (18)
L7 Updates done (13)
API calls: {'create': 38, 'links': 1, 'updates': 1}

Sample → D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\sample_coverage.csv
  Contacts rows: 13 · Pipelines rows: 9 · Students rows: 13
  Stage groups: {'Dead': 6, 'Enrolled': 4, 'Aged Prospect': 3}
  C17 rows: {3: 3, 5: 4, 7: 1, 12: 1, 15: 1, 16: 2, 18: 1} | row 19: 3
  Student Status: {'Lost': 6, 'Past Student': 6, 'Gameplan': 1}
  Student DB groups: {'Inactive': 6}
  Family DB groups: {'Inactive': 4}
  Edge cases: {}
```

Issues logged in this run (35): UNKNOWN_VALUE 26 · INVALID_FORMAT 6 · EXCLUDED 2 · NOTES_NOT_SPLIT 1

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2049 | Grade Level | Longfellow MS | Grade Level: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2049 | School | FCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2049 | Grade Level | Longfellow MS | Grade Level: not a label |
| UNKNOWN_VALUE | Student Database | 2049 | School | FCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2049 | School District | Online (Google) | School District: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2068 | Grade Level | Spring Hill ES | Grade Level: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2068 | School | FCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2068 | Grade Level | Spring Hill ES | Grade Level: not a label |
| UNKNOWN_VALUE | Student Database | 2068 | School | FCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2068 | School District | Online (Google) | School District: not a label |
| INVALID_FORMAT | Leads Pipeline | 3807 | Primary Home Phone | na | C3: phone has no digits |
| INVALID_FORMAT | Leads Pipeline | 3807 | Secondary Home Phone | na | C3: phone has no digits |
| INVALID_FORMAT | Leads Pipeline | 3807 | Secondary Work Phone | na | C3: phone has no digits |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2048 | Grade Level | Washington-Liberty HS (Washington Lee HS, W&L HS) | Grade Level: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2048 | School | APS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | Grade Level | Washington-Liberty HS (Washington Lee HS, W&L HS) | Grade Level: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | School | APS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | School District | Referral (Friend) | School District: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2069 | School | FCCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2069 | School | FCCPS | School: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3849 | Planned Packages | YTS (128 hours) | Planned Packages: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3849 | Packages Recommended | YTS (128 hours) | Packages Recommended: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3849 | Packages Recommended | YTS (96 hours) | Packages Recommended: not a label |
| UNKNOWN_VALUE | Student Database | 2061 | School District | Referral (Word of Mouth) | School District: not a label |
| UNKNOWN_VALUE | Student Database | 2062 | School District | Sibling of Current / Past Student | School District: not a label |
| INVALID_FORMAT | Leads Pipeline | 24 | Primary Work Phone | Intl | C3: phone has no digits |
| INVALID_FORMAT | Contacts | 6142 | Item Name (Guardian Name) |  | B1 #1: no Name / First / Last Name and no student → item name fallback 'Contact 6142' (ask Bilal) |
| INVALID_FORMAT | Leads Pipeline | 6142 | Email | <Contact's+E-mail> | C25: not a valid email |
| UNKNOWN_VALUE | Leads Pipeline | 3866 | Planned Packages | YTS (320 hours) | Planned Packages: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3866 | Planned Packages | YTS (256 hours) | Planned Packages: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3866 | Packages Recommended | Month-to-month Robust Academic Mentorship Program (RAMP) | Packages Recommended: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3866 | Packages Recommended | YTS (256 hours) | Packages Recommended: not a label |
| NOTES_NOT_SPLIT | Pipelines | 368 |  |  | 1/2/2/2 parts |

## 12/10/2026 21:41:49 — verify_load.py --records Students:2049,Students:2068,Students:2048,Students:2069,Students:2061,Students:2062,Contacts:24,Contacts:3807,Contacts:6142,Contacts:1844,Contacts:5610,Students:1715,Students:2607,Pipelines:674

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2049,Students:2068,Students:2048,Students:2069,Students:2061,Students:2062,Contacts:24,Contacts:3807,Contacts:6142,Contacts:1844,Contacts:5610,Students:1715,Students:2607,Pipelines:674`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:42:00 · status: **OK**

Output:

```
Plan: 13 Leads items · 13 subitems · 6 Student DB · 4 Family DB · 1 Test Scores · 1 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  College Planning             ok       53
  Family Database              ok       36
  Leads Pipeline               DIFF     1
  Leads Pipeline               ok       1702
  Leads Pipeline — Subitems    ok       221
  Student Database             ok       558
  Test Scores                  ok       143
Columns with differences:
  Leads Pipeline · Legacy Note (Family): 1
```

## 12/10/2026 21:39:30 — test_cases.py --yes — data mismatch / rule-breaking cases

- Command: `python Data_Migration/tools/test_cases.py --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:42:37 · status: **OK**

Output:

```
Student Database             ok       558
  Test Scores                  ok       143
Columns with differences:
  Leads Pipeline · Legacy Note (Family): 1
 

| Case | Check | Result | Monday / detail |
|---|---|---|---|
| 1 | subitem created | ✅ PASS | 13762803275 |
| 1 | School blank | ✅ PASS |  |
| 1 | Grade Level blank | ✅ PASS |  |
| 1 | 'FCPS' in Legacy Note | ✅ PASS | Grade Level: Longfellow MS
School Name: FCPS
First Name: Violet
Last Name: Zimmitti
Student Email Opt-In: Single Opt-in
 |
| 1 | 'FCPS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 1 | 'Longfellow MS' in Legacy Note | ✅ PASS | Grade Level: Longfellow MS
School Name: FCPS
First Name: Violet
Last Name: Zimmitti
Student Email Opt-In: Single Opt-in
 |
| 1 | 'Longfellow MS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 1 | 'Online (Google)' in Legacy Note | ✅ PASS | Grade Level: Longfellow MS
School Name: FCPS
First Name: Violet
Last Name: Zimmitti
Student Email Opt-In: Single Opt-in
 |
| 1 | 'Online (Google)' logged UNKNOWN_VALUE | ✅ PASS |  |
| 2 | subitem created | ✅ PASS | 13762820441 |
| 2 | School blank | ✅ PASS |  |
| 2 | Grade Level blank | ✅ PASS |  |
| 2 | 'FCPS' in Legacy Note | ✅ PASS | Grade Level: Spring Hill ES
School Name: FCPS
First Name: Talya
Last Name: Voit
Student Email Opt-In: Single Opt-in
Stud |
| 2 | 'FCPS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 2 | 'Spring Hill ES' in Legacy Note | ✅ PASS | Grade Level: Spring Hill ES
School Name: FCPS
First Name: Talya
Last Name: Voit
Student Email Opt-In: Single Opt-in
Stud |
| 2 | 'Spring Hill ES' logged UNKNOWN_VALUE | ✅ PASS |  |
| 2 | 'Online (Google)' in Legacy Note | ✅ PASS | Grade Level: Spring Hill ES
School Name: FCPS
First Name: Talya
Last Name: Voit
Student Email Opt-In: Single Opt-in
Stud |
| 2 | 'Online (Google)' logged UNKNOWN_VALUE | ✅ PASS |  |
| 3 | subitem created | ✅ PASS | 13762808101 |
| 3 | School blank | ✅ PASS |  |
| 3 | Grade Level blank | ✅ PASS |  |
| 3 | 'APS' in Legacy Note | ✅ PASS | Grade Level: Washington-Liberty HS (Washington Lee HS, W&L HS)
School Name: APS
First Name: Grace
Last Name: Kane
Studen |
| 3 | 'APS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 3 | 'Washington-Liberty HS' in Legacy Note | ✅ PASS | Grade Level: Washington-Liberty HS (Washington Lee HS, W&L HS)
School Name: APS
First Name: Grace
Last Name: Kane
Studen |
| 3 | 'Washington-Liberty HS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 3 | 'Referral (Friend)' in Legacy Note | ✅ PASS | Grade Level: Washington-Liberty HS (Washington Lee HS, W&L HS)
School Name: APS
First Name: Grace
Last Name: Kane
Studen |
| 3 | 'Referral (Friend)' logged UNKNOWN_VALUE | ✅ PASS |  |
| 4 | School blank | ✅ PASS |  |
| 4 | 'FCCPS' in Legacy Note | ✅ PASS | School Name: FCCPS
First Name: Carolina
Last Name: Ferguson
Grade Level: Other
School - Other: Oak Street ES
School Dist |
| 4 | Grade Level = Other | ✅ PASS | Other |
| 4 | School District 'Other' kept (C20 line, never-enrolled) | ✅ PASS |  |
| 5 | Student DB item created | ✅ PASS | 13762835357 |
| 5 | School loads normally | ✅ PASS | Washington-Liberty HS (W&L HS, formerly Washington Lee HS) |
| 5 | 'Referral (Word of Mouth)' in Legacy Note | ✅ PASS | Date Modified (Ontraport): 05/24/2023
Date Added (Ontraport): 10/04/2022
School District: Referral (Word of Mouth) |
| 5 | logged UNKNOWN_VALUE | ✅ PASS |  |
| 5 | District = school's district (rev 9 B2) — not the marketing value | ✅ PASS | APS |
| 6 | Student DB item created | ✅ PASS | 13762815334 |
| 6 | School loads normally | ✅ PASS | Yorktown HS |
| 6 | 'Sibling of Current / Past Student' in Legacy Note | ✅ PASS | Date Modified (Ontraport): 06/22/2023
Date Added (Ontraport): 10/05/2022
School District: Sibling of Current / Past Stud |
| 6 | logged UNKNOWN_VALUE | ✅ PASS |  |
| 6 | District = school's district (rev 9 B2) — not the marketing value | ✅ PASS | APS |
| 7 | family item created | ✅ PASS | 13762830957 |
| 7 | phone loaded only if Monday accepted it, else Legacy Note + INVALID_FORMAT | ✅ PASS | column='244942440528' · in note=False |
| 8 | family item created | ✅ PASS | 13762819773 |
| 8 | phone loaded only if Monday accepted it, else Legacy Note + INVALID_FORMAT | ✅ PASS | column='' · in note=True |
| 9 | item created with a fallback name | ✅ PASS | Contact 6142 |
| 9 | Email blank | ✅ PASS |  |
| 9 | placeholder email in Legacy Note | ❌ FAIL | Date Modified (Ontraport): 10/02/2026
Email: |
| 9 | logged INVALID_FORMAT | ✅ PASS |  |
| 10 | 'Distric' → D.C. (B1 Primary State rule) | ✅ PASS | D.C. |
| 11 | Zip '9959' → '09959' | ✅ PASS | 09959 |
| 12 | Composite Percentile = 99 | ✅ PASS | 99 |
| 12 | full text in Notes - Ac.SAT 1 | ✅ PASS | Submission2 by MSS 2/14/23 · Composite Percentile (Ontraport): 99th NRSP, 96th UP |
| 13 | column = first 1,900 chars + '… (full text in Updates)' | ✅ PASS | 1893 chars |
| 13 | full text posted as an Update | ✅ PASS | 2 update(s) |
| 14 | RAMP not loaded, other packages loaded | ✅ PASS | Month-to-month Guided Study Hall, Prepay (192 hours), Prepay (160 hours), Prepay (128 hours) |
| 14 | RAMP in Legacy Note | ✅ PASS |  |
| 14 | logged UNKNOWN_VALUE | ✅ PASS |  |
| 15 | offline: 'Directorâ€™s Office' repaired | ✅ PASS | Director’s Office |
| 15 | offline: email with 'Â' + hidden space cleaned and valid | ✅ PASS | 'jane@mail.com' |
| 15 | offline: phone '703-555-1234 x12' not a clean phone (→ Monday reject → Legacy Note) | ✅ PASS | ('703555123412', False) |
| 15 | offline: '_x000D_' removed from notes | ✅ PASS | a
b |
| 16 | offline: '2-30-2023' is not a date (→ blank + Legacy Note + INVALID_FORMAT) | ✅ PASS |  |
| 16 | offline: 'Hamm MS' → Dorothy Hamm MS | ✅ PASS | ('Dorothy Hamm MS (Hamm MS)', '') |
| all | no new label created (School, Grade, District, State, Source, Packages) | ✅ PASS | counts unchanged |
| all | every UNKNOWN_VALUE / INVALID_FORMAT value of these records is in a Legacy Note | ❌ FAIL | [('6142', 'Primary Email', "<contact's+e-mail>"), ('6142', 'Email', "<Contact's+E-mail>")] |
| all | no API_ERROR for these records | ❌ FAIL |  |

64 PASS · 3 FAIL
```

Issues logged in this run (35): UNKNOWN_VALUE 26 · INVALID_FORMAT 6 · EXCLUDED 2 · NOTES_NOT_SPLIT 1

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2049 | Grade Level | Longfellow MS | Grade Level: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2049 | School | FCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2049 | Grade Level | Longfellow MS | Grade Level: not a label |
| UNKNOWN_VALUE | Student Database | 2049 | School | FCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2049 | School District | Online (Google) | School District: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2068 | Grade Level | Spring Hill ES | Grade Level: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2068 | School | FCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2068 | Grade Level | Spring Hill ES | Grade Level: not a label |
| UNKNOWN_VALUE | Student Database | 2068 | School | FCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2068 | School District | Online (Google) | School District: not a label |
| INVALID_FORMAT | Leads Pipeline | 3807 | Primary Home Phone | na | C3: phone has no digits |
| INVALID_FORMAT | Leads Pipeline | 3807 | Secondary Home Phone | na | C3: phone has no digits |
| INVALID_FORMAT | Leads Pipeline | 3807 | Secondary Work Phone | na | C3: phone has no digits |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2048 | Grade Level | Washington-Liberty HS (Washington Lee HS, W&L HS) | Grade Level: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2048 | School | APS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | Grade Level | Washington-Liberty HS (Washington Lee HS, W&L HS) | Grade Level: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | School | APS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | School District | Referral (Friend) | School District: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2069 | School | FCCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2069 | School | FCCPS | School: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3849 | Planned Packages | YTS (128 hours) | Planned Packages: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3849 | Packages Recommended | YTS (128 hours) | Packages Recommended: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3849 | Packages Recommended | YTS (96 hours) | Packages Recommended: not a label |
| UNKNOWN_VALUE | Student Database | 2061 | School District | Referral (Word of Mouth) | School District: not a label |
| UNKNOWN_VALUE | Student Database | 2062 | School District | Sibling of Current / Past Student | School District: not a label |
| INVALID_FORMAT | Leads Pipeline | 24 | Primary Work Phone | Intl | C3: phone has no digits |
| INVALID_FORMAT | Contacts | 6142 | Item Name (Guardian Name) |  | B1 #1: no Name / First / Last Name and no student → item name fallback 'Contact 6142' (ask Bilal) |
| INVALID_FORMAT | Leads Pipeline | 6142 | Email | <Contact's+E-mail> | C25: not a valid email |
| UNKNOWN_VALUE | Leads Pipeline | 3866 | Planned Packages | YTS (320 hours) | Planned Packages: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3866 | Planned Packages | YTS (256 hours) | Planned Packages: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3866 | Packages Recommended | Month-to-month Robust Academic Mentorship Program (RAMP) | Packages Recommended: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3866 | Packages Recommended | YTS (256 hours) | Packages Recommended: not a label |
| NOTES_NOT_SPLIT | Pipelines | 368 |  |  | 1/2/2/2 parts |

## 12/10/2026 21:44:52 — migrate.py --reset --records Students:2049,Students:2068,Students:2048,Students:2069,Students:2061,Students:2062,Contacts:24,Contacts:3807,Contacts:6142,Contacts:1844,Contacts:5610,Students:1715,Students:2607,Pipelines:674 --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --reset --records Students:2049,Students:2068,Students:2048,Students:2069,Students:2061,Students:2062,Contacts:24,Contacts:3807,Contacts:6142,Contacts:1844,Contacts:5610,Students:1715,Students:2607,Pipelines:674 --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:46:03 · status: **OK**

Output:

```
Deleting 51 item(s) of 13 famil(ies) / 0 orphan(s) (subitems go with their Leads item).
Deleted; 64 item_map row(s) removed. Other items untouched.
```

## 12/10/2026 21:46:04 — migrate.py --records Students:2049 --allow-missing-headers --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --records Students:2049 --allow-missing-headers --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:46:16 · status: **OK**

Output:

```
⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers: Students: Application 1, Application 2, Application 3, Application 4, Application 5, Application 6, Application 7, Application 8, Application 9, Application 10
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
L1 Leads items done
L2 subitems done
L3 Student Database done
L4 Family Database done
L5 Test Scores / College Planning done
L6 links done (0)
L7 Updates done (1)
API calls: {'create': 2, 'updates': 1}

Sample → D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\sample_coverage.csv
  Contacts rows: 1 · Pipelines rows: 1 · Students rows: 1
  Stage groups: {'Dead': 1}
  C17 rows: {5: 1} | row 19: 0
  Student Status: {'Lost': 1}
  Student DB groups: {}
  Family DB groups: {}
  Edge cases: {}
```

Issues logged in this run (7): UNKNOWN_VALUE 5 · EXCLUDED 2

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2049 | Grade Level | Longfellow MS | Grade Level: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2049 | School | FCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2049 | Grade Level | Longfellow MS | Grade Level: not a label |
| UNKNOWN_VALUE | Student Database | 2049 | School | FCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2049 | School District | Online (Google) | School District: not a label |

## 12/10/2026 21:46:17 — verify_load.py --records Students:2049

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2049`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:46:25 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 21:46:26 — migrate.py --records Students:2068 --allow-missing-headers --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --records Students:2068 --allow-missing-headers --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:46:36 · status: **OK**

Output:

```
⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers: Students: Application 1, Application 2, Application 3, Application 4, Application 5, Application 6, Application 7, Application 8, Application 9, Application 10
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
L1 Leads items done
L2 subitems done
L3 Student Database done
L4 Family Database done
L5 Test Scores / College Planning done
L6 links done (0)
L7 Updates done (0)
API calls: {'create': 2}

Sample → D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\sample_coverage.csv
  Contacts rows: 1 · Pipelines rows: 0 · Students rows: 1
  Stage groups: {'Dead': 1}
  C17 rows: {16: 1} | row 19: 0
  Student Status: {'Lost': 1}
  Student DB groups: {}
  Family DB groups: {}
  Edge cases: {}
```

Issues logged in this run (7): UNKNOWN_VALUE 5 · EXCLUDED 2

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2068 | Grade Level | Spring Hill ES | Grade Level: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2068 | School | FCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2068 | Grade Level | Spring Hill ES | Grade Level: not a label |
| UNKNOWN_VALUE | Student Database | 2068 | School | FCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2068 | School District | Online (Google) | School District: not a label |

## 12/10/2026 21:46:37 — verify_load.py --records Students:2068

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2068`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:46:45 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 21:46:46 — migrate.py --records Students:2048 --allow-missing-headers --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --records Students:2048 --allow-missing-headers --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:47:01 · status: **OK**

Output:

```
⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers: Students: Application 1, Application 2, Application 3, Application 4, Application 5, Application 6, Application 7, Application 8, Application 9, Application 10
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
L1 Leads items done
L2 subitems done
L3 Student Database done
L4 Family Database done
L5 Test Scores / College Planning done
L6 links done (0)
L7 Updates done (1)
API calls: {'create': 2, 'updates': 1}

Sample → D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\sample_coverage.csv
  Contacts rows: 1 · Pipelines rows: 1 · Students rows: 1
  Stage groups: {'Dead': 1}
  C17 rows: {5: 1} | row 19: 0
  Student Status: {'Lost': 1}
  Student DB groups: {}
  Family DB groups: {}
  Edge cases: {}
```

Issues logged in this run (10): UNKNOWN_VALUE 5 · INVALID_FORMAT 3 · EXCLUDED 2

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| INVALID_FORMAT | Leads Pipeline | 3807 | Primary Home Phone | na | C3: phone has no digits |
| INVALID_FORMAT | Leads Pipeline | 3807 | Secondary Home Phone | na | C3: phone has no digits |
| INVALID_FORMAT | Leads Pipeline | 3807 | Secondary Work Phone | na | C3: phone has no digits |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2048 | Grade Level | Washington-Liberty HS (Washington Lee HS, W&L HS) | Grade Level: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2048 | School | APS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | Grade Level | Washington-Liberty HS (Washington Lee HS, W&L HS) | Grade Level: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | School | APS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | School District | Referral (Friend) | School District: not a label |

## 12/10/2026 21:47:02 — verify_load.py --records Students:2048

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2048`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:47:09 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 21:47:10 — migrate.py --records Students:2069 --allow-missing-headers --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --records Students:2069 --allow-missing-headers --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:47:20 · status: **OK**

Output:

```
⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers: Students: Application 1, Application 2, Application 3, Application 4, Application 5, Application 6, Application 7, Application 8, Application 9, Application 10
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
L1 Leads items done
L2 subitems done
L3 Student Database done
L4 Family Database done
L5 Test Scores / College Planning done
L6 links done (0)
L7 Updates done (1)
API calls: {'create': 2, 'updates': 1}

Sample → D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\sample_coverage.csv
  Contacts rows: 1 · Pipelines rows: 1 · Students rows: 1
  Stage groups: {'Dead': 1}
  C17 rows: {5: 1} | row 19: 0
  Student Status: {'Lost': 1}
  Student DB groups: {}
  Family DB groups: {}
  Edge cases: {}
```

Issues logged in this run (4): EXCLUDED 2 · UNKNOWN_VALUE 2

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2069 | School | FCCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2069 | School | FCCPS | School: not a label |

## 12/10/2026 21:47:21 — verify_load.py --records Students:2069

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2069`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:47:29 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 21:47:30 — migrate.py --records Students:2061 --allow-missing-headers --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --records Students:2061 --allow-missing-headers --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:47:49 · status: **OK**

Output:

```
⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers: Students: Application 1, Application 2, Application 3, Application 4, Application 5, Application 6, Application 7, Application 8, Application 9, Application 10
Plan: 1 Leads items · 1 subitems · 1 Student DB · 1 Family DB · 0 Test Scores · 0 College Planning
L1 Leads items done
L2 subitems done
L3 Student Database done
L4 Family Database done
L5 Test Scores / College Planning done
L6 links done (3)
L7 Updates done (0)
API calls: {'create': 4, 'links': 1}

Sample → D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\sample_coverage.csv
  Contacts rows: 1 · Pipelines rows: 1 · Students rows: 1
  Stage groups: {'Enrolled': 1}
  C17 rows: {3: 1} | row 19: 0
  Student Status: {'Past Student': 1}
  Student DB groups: {'Inactive': 1}
  Family DB groups: {'Inactive': 1}
  Edge cases: {}
```

Issues logged in this run (6): UNKNOWN_VALUE 4 · EXCLUDED 2

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| UNKNOWN_VALUE | Leads Pipeline | 3849 | Planned Packages | YTS (128 hours) | Planned Packages: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3849 | Packages Recommended | YTS (128 hours) | Packages Recommended: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3849 | Packages Recommended | YTS (96 hours) | Packages Recommended: not a label |
| UNKNOWN_VALUE | Student Database | 2061 | School District | Referral (Word of Mouth) | School District: not a label |

## 12/10/2026 21:47:51 — verify_load.py --records Students:2061

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2061`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:47:59 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 1 Student DB · 1 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Family Database              ok       9
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
  Student Database             ok       93
```

## 12/10/2026 21:48:01 — migrate.py --records Students:2062 --allow-missing-headers --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --records Students:2062 --allow-missing-headers --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:48:34 · status: **OK**

Output:

```
⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers: Students: Application 1, Application 2, Application 3, Application 4, Application 5, Application 6, Application 7, Application 8, Application 9, Application 10
Plan: 1 Leads items · 2 subitems · 2 Student DB · 1 Family DB · 0 Test Scores · 1 College Planning
L1 Leads items done
L2 subitems done
L3 Student Database done
L4 Family Database done
L5 Test Scores / College Planning done
L6 links done (6)
L7 Updates done (1)
API calls: {'create': 7, 'links': 1, 'updates': 1}

Sample → D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\sample_coverage.csv
  Contacts rows: 1 · Pipelines rows: 1 · Students rows: 2
  Stage groups: {'Enrolled': 1}
  C17 rows: {3: 1} | row 19: 0
  Student Status: {'Past Student': 2}
  Student DB groups: {'Inactive': 2}
  Family DB groups: {'Inactive': 1}
  Edge cases: {}
```

Issues logged in this run (3): EXCLUDED 2 · UNKNOWN_VALUE 1

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| UNKNOWN_VALUE | Student Database | 2062 | School District | Sibling of Current / Past Student | School District: not a label |

## 12/10/2026 21:48:35 — verify_load.py --records Students:2062

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2062`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:48:43 · status: **OK**

Output:

```
Plan: 1 Leads items · 2 subitems · 2 Student DB · 1 Family DB · 0 Test Scores · 1 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  College Planning             ok       53
  Family Database              ok       9
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       34
  Student Database             ok       186
```

## 12/10/2026 21:48:45 — migrate.py --records Contacts:24 --allow-missing-headers --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --records Contacts:24 --allow-missing-headers --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:48:56 · status: **OK**

Output:

```
⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers: Students: Application 1, Application 2, Application 3, Application 4, Application 5, Application 6, Application 7, Application 8, Application 9, Application 10
Plan: 1 Leads items · 2 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
L1 Leads items done
L2 subitems done
L3 Student Database done
L4 Family Database done
L5 Test Scores / College Planning done
L6 links done (0)
L7 Updates done (1)
API calls: {'create': 3, 'updates': 1}

Sample → D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\sample_coverage.csv
  Contacts rows: 1 · Pipelines rows: 0 · Students rows: 2
  Stage groups: {'Dead': 1}
  C17 rows: {16: 1} | row 19: 0
  Student Status: {'Lost': 2}
  Student DB groups: {}
  Family DB groups: {}
  Edge cases: {}
```

Issues logged in this run (3): EXCLUDED 2 · INVALID_FORMAT 1

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| INVALID_FORMAT | Leads Pipeline | 24 | Primary Work Phone | Intl | C3: phone has no digits |

## 12/10/2026 21:48:58 — verify_load.py --records Contacts:24

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Contacts:24`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:49:05 · status: **OK**

Output:

```
Plan: 1 Leads items · 2 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       34
```

## 12/10/2026 21:49:07 — migrate.py --records Contacts:3807 --allow-missing-headers --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --records Contacts:3807 --allow-missing-headers --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:49:12 · status: **OK**

Output:

```
⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers: Students: Application 1, Application 2, Application 3, Application 4, Application 5, Application 6, Application 7, Application 8, Application 9, Application 10
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
L1 Leads items done
L2 subitems done
L3 Student Database done
L4 Family Database done
L5 Test Scores / College Planning done
L6 links done (0)
L7 Updates done (0)
API calls: {}

Sample → D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\sample_coverage.csv
  Contacts rows: 1 · Pipelines rows: 1 · Students rows: 1
  Stage groups: {'Dead': 1}
  C17 rows: {5: 1} | row 19: 0
  Student Status: {'Lost': 1}
  Student DB groups: {}
  Family DB groups: {}
  Edge cases: {}
```

Issues logged in this run (10): UNKNOWN_VALUE 5 · INVALID_FORMAT 3 · EXCLUDED 2

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| INVALID_FORMAT | Leads Pipeline | 3807 | Primary Home Phone | na | C3: phone has no digits |
| INVALID_FORMAT | Leads Pipeline | 3807 | Secondary Home Phone | na | C3: phone has no digits |
| INVALID_FORMAT | Leads Pipeline | 3807 | Secondary Work Phone | na | C3: phone has no digits |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2048 | Grade Level | Washington-Liberty HS (Washington Lee HS, W&L HS) | Grade Level: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2048 | School | APS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | Grade Level | Washington-Liberty HS (Washington Lee HS, W&L HS) | Grade Level: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | School | APS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | School District | Referral (Friend) | School District: not a label |

## 12/10/2026 21:49:14 — verify_load.py --records Contacts:3807

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Contacts:3807`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:49:20 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 21:49:22 — migrate.py --records Contacts:6142 --allow-missing-headers --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --records Contacts:6142 --allow-missing-headers --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:49:29 · status: **OK**

Output:

```
⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers: Students: Application 1, Application 2, Application 3, Application 4, Application 5, Application 6, Application 7, Application 8, Application 9, Application 10
Plan: 1 Leads items · 0 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
L1 Leads items done
L2 subitems done
L3 Student Database done
L4 Family Database done
L5 Test Scores / College Planning done
L6 links done (0)
L7 Updates done (0)
API calls: {'create': 1}

Sample → D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\sample_coverage.csv
  Contacts rows: 1 · Pipelines rows: 0 · Students rows: 0
  Stage groups: {'Aged Prospect': 1}
  C17 rows: {18: 1} | row 19: 1
  Student Status: {}
  Student DB groups: {}
  Family DB groups: {}
  Edge cases: {}
```

Issues logged in this run (4): EXCLUDED 2 · INVALID_FORMAT 2

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| INVALID_FORMAT | Contacts | 6142 | Item Name (Guardian Name) |  | B1 #1: no Name / First / Last Name and no student → item name fallback 'Contact 6142' (ask Bilal) |
| INVALID_FORMAT | Leads Pipeline | 6142 | Email | <Contact's+E-mail> | C25: not a valid email |

## 12/10/2026 21:49:30 — verify_load.py --records Contacts:6142

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Contacts:6142`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:49:36 · status: **OK**

Output:

```
Plan: 1 Leads items · 0 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
```

## 12/10/2026 21:49:37 — migrate.py --records Contacts:1844 --allow-missing-headers --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --records Contacts:1844 --allow-missing-headers --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:49:45 · status: **OK**

Output:

```
⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers: Students: Application 1, Application 2, Application 3, Application 4, Application 5, Application 6, Application 7, Application 8, Application 9, Application 10
Plan: 1 Leads items · 0 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
L1 Leads items done
L2 subitems done
L3 Student Database done
L4 Family Database done
L5 Test Scores / College Planning done
L6 links done (0)
L7 Updates done (1)
API calls: {'create': 1, 'updates': 1}

Sample → D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\sample_coverage.csv
  Contacts rows: 1 · Pipelines rows: 1 · Students rows: 0
  Stage groups: {'Dead': 1}
  C17 rows: {5: 1} | row 19: 0
  Student Status: {}
  Student DB groups: {}
  Family DB groups: {}
  Edge cases: {}
```

Issues logged in this run (3): EXCLUDED 2 · NOTES_NOT_SPLIT 1

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| NOTES_NOT_SPLIT | Pipelines | 368 |  |  | 1/2/2/2 parts |

## 12/10/2026 21:49:46 — verify_load.py --records Contacts:1844

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Contacts:1844`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:49:53 · status: **OK**

Output:

```
Plan: 1 Leads items · 0 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
```

## 12/10/2026 21:49:54 — migrate.py --records Contacts:5610 --allow-missing-headers --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --records Contacts:5610 --allow-missing-headers --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:50:03 · status: **OK**

Output:

```
⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers: Students: Application 1, Application 2, Application 3, Application 4, Application 5, Application 6, Application 7, Application 8, Application 9, Application 10
Plan: 1 Leads items · 0 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
L1 Leads items done
L2 subitems done
L3 Student Database done
L4 Family Database done
L5 Test Scores / College Planning done
L6 links done (0)
L7 Updates done (0)
API calls: {'create': 1}

Sample → D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\sample_coverage.csv
  Contacts rows: 1 · Pipelines rows: 1 · Students rows: 0
  Stage groups: {'Aged Prospect': 1}
  C17 rows: {12: 1} | row 19: 1
  Student Status: {}
  Student DB groups: {}
  Family DB groups: {}
  Edge cases: {}
```

Issues logged in this run (2): EXCLUDED 2

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |

## 12/10/2026 21:50:04 — verify_load.py --records Contacts:5610

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Contacts:5610`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:50:10 · status: **OK**

Output:

```
Plan: 1 Leads items · 0 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
```

## 12/10/2026 21:50:11 — migrate.py --records Students:1715 --allow-missing-headers --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --records Students:1715 --allow-missing-headers --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:50:42 · status: **OK**

Output:

```
⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers: Students: Application 1, Application 2, Application 3, Application 4, Application 5, Application 6, Application 7, Application 8, Application 9, Application 10
Plan: 1 Leads items · 2 subitems · 2 Student DB · 1 Family DB · 1 Test Scores · 0 College Planning
L1 Leads items done
L2 subitems done
L3 Student Database done
L4 Family Database done
L5 Test Scores / College Planning done
L6 links done (6)
L7 Updates done (3)
API calls: {'create': 7, 'links': 1, 'updates': 1}

Sample → D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\sample_coverage.csv
  Contacts rows: 1 · Pipelines rows: 0 · Students rows: 2
  Stage groups: {'Enrolled': 1}
  C17 rows: {15: 1} | row 19: 0
  Student Status: {'Past Student': 2}
  Student DB groups: {'Inactive': 2}
  Family DB groups: {'Inactive': 1}
  Edge cases: {}
```

Issues logged in this run (2): EXCLUDED 2

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |

## 12/10/2026 21:50:44 — verify_load.py --records Students:1715

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:1715`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:50:51 · status: **OK**

Output:

```
Plan: 1 Leads items · 2 subitems · 2 Student DB · 1 Family DB · 1 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Family Database              ok       9
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       34
  Student Database             ok       186
  Test Scores                  ok       143
```

## 12/10/2026 21:50:53 — migrate.py --records Students:2607 --allow-missing-headers --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --records Students:2607 --allow-missing-headers --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:51:04 · status: **OK**

Output:

```
⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers: Students: Application 1, Application 2, Application 3, Application 4, Application 5, Application 6, Application 7, Application 8, Application 9, Application 10
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
L1 Leads items done
L2 subitems done
L3 Student Database done
L4 Family Database done
L5 Test Scores / College Planning done
L6 links done (0)
L7 Updates done (3)
API calls: {'create': 2, 'updates': 1}

Sample → D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\sample_coverage.csv
  Contacts rows: 1 · Pipelines rows: 1 · Students rows: 1
  Stage groups: {'Aged Prospect': 1}
  C17 rows: {7: 1} | row 19: 1
  Student Status: {'Gameplan': 1}
  Student DB groups: {}
  Family DB groups: {}
  Edge cases: {}
```

Issues logged in this run (2): EXCLUDED 2

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |

## 12/10/2026 21:51:05 — verify_load.py --records Students:2607

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2607`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:51:13 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 21:51:14 — migrate.py --records Pipelines:674 --allow-missing-headers --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --records Pipelines:674 --allow-missing-headers --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:51:35 · status: **OK**

Output:

```
⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers: Students: Application 1, Application 2, Application 3, Application 4, Application 5, Application 6, Application 7, Application 8, Application 9, Application 10
Plan: 1 Leads items · 1 subitems · 1 Student DB · 1 Family DB · 0 Test Scores · 0 College Planning
L1 Leads items done
L2 subitems done
L3 Student Database done
L4 Family Database done
L5 Test Scores / College Planning done
L6 links done (3)
L7 Updates done (1)
API calls: {'create': 4, 'links': 1, 'updates': 1}

Sample → D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\sample_coverage.csv
  Contacts rows: 1 · Pipelines rows: 1 · Students rows: 1
  Stage groups: {'Enrolled': 1}
  C17 rows: {3: 1} | row 19: 0
  Student Status: {'Past Student': 1}
  Student DB groups: {'Inactive': 1}
  Family DB groups: {'Inactive': 1}
  Edge cases: {}
```

Issues logged in this run (6): UNKNOWN_VALUE 4 · EXCLUDED 2

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| UNKNOWN_VALUE | Leads Pipeline | 3866 | Planned Packages | YTS (320 hours) | Planned Packages: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3866 | Planned Packages | YTS (256 hours) | Planned Packages: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3866 | Packages Recommended | Month-to-month Robust Academic Mentorship Program (RAMP) | Packages Recommended: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3866 | Packages Recommended | YTS (256 hours) | Packages Recommended: not a label |

## 12/10/2026 21:51:37 — verify_load.py --records Pipelines:674

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Pipelines:674`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:51:44 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 1 Student DB · 1 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Family Database              ok       9
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
  Student Database             ok       93
```

## 12/10/2026 21:44:49 — test_cases.py --yes — data mismatch / rule-breaking cases

- Command: `python Data_Migration/tools/test_cases.py --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:52:15 · status: **OK**

Output:

```
elines:674 | Leads Pipeline | 3866 | 13762944662 | 131 | 76 | — |
| Pipelines:674 | Leads Pipeline — Subitems | 2080 | 13762931486 | 17 | 11 | — |
| Pipelines:674 | Student Database | 2080 | 13762957974 | 93 | 37 | — |

| Case | Check | Result | Monday / detail |
|---|---|---|---|
| 1 | subitem created | ✅ PASS | 13762891125 |
| 1 | School blank | ✅ PASS |  |
| 1 | Grade Level blank | ✅ PASS |  |
| 1 | 'FCPS' in Legacy Note | ✅ PASS | Grade Level: Longfellow MS
School Name: FCPS
First Name: Violet
Last Name: Zimmitti
Student Email Opt-In: Single Opt-in
 |
| 1 | 'FCPS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 1 | 'Longfellow MS' in Legacy Note | ✅ PASS | Grade Level: Longfellow MS
School Name: FCPS
First Name: Violet
Last Name: Zimmitti
Student Email Opt-In: Single Opt-in
 |
| 1 | 'Longfellow MS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 1 | 'Online (Google)' in Legacy Note | ✅ PASS | Grade Level: Longfellow MS
School Name: FCPS
First Name: Violet
Last Name: Zimmitti
Student Email Opt-In: Single Opt-in
 |
| 1 | 'Online (Google)' logged UNKNOWN_VALUE | ✅ PASS |  |
| 2 | subitem created | ✅ PASS | 13762907664 |
| 2 | School blank | ✅ PASS |  |
| 2 | Grade Level blank | ✅ PASS |  |
| 2 | 'FCPS' in Legacy Note | ✅ PASS | Grade Level: Spring Hill ES
School Name: FCPS
First Name: Talya
Last Name: Voit
Student Email Opt-In: Single Opt-in
Stud |
| 2 | 'FCPS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 2 | 'Spring Hill ES' in Legacy Note | ✅ PASS | Grade Level: Spring Hill ES
School Name: FCPS
First Name: Talya
Last Name: Voit
Student Email Opt-In: Single Opt-in
Stud |
| 2 | 'Spring Hill ES' logged UNKNOWN_VALUE | ✅ PASS |  |
| 2 | 'Online (Google)' in Legacy Note | ✅ PASS | Grade Level: Spring Hill ES
School Name: FCPS
First Name: Talya
Last Name: Voit
Student Email Opt-In: Single Opt-in
Stud |
| 2 | 'Online (Google)' logged UNKNOWN_VALUE | ✅ PASS |  |
| 3 | subitem created | ✅ PASS | 13762902541 |
| 3 | School blank | ✅ PASS |  |
| 3 | Grade Level blank | ✅ PASS |  |
| 3 | 'APS' in Legacy Note | ✅ PASS | Grade Level: Washington-Liberty HS (Washington Lee HS, W&L HS)
School Name: APS
First Name: Grace
Last Name: Kane
Studen |
| 3 | 'APS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 3 | 'Washington-Liberty HS' in Legacy Note | ✅ PASS | Grade Level: Washington-Liberty HS (Washington Lee HS, W&L HS)
School Name: APS
First Name: Grace
Last Name: Kane
Studen |
| 3 | 'Washington-Liberty HS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 3 | 'Referral (Friend)' in Legacy Note | ✅ PASS | Grade Level: Washington-Liberty HS (Washington Lee HS, W&L HS)
School Name: APS
First Name: Grace
Last Name: Kane
Studen |
| 3 | 'Referral (Friend)' logged UNKNOWN_VALUE | ✅ PASS |  |
| 4 | School blank | ✅ PASS |  |
| 4 | 'FCCPS' in Legacy Note | ✅ PASS | School Name: FCCPS
First Name: Carolina
Last Name: Ferguson
Grade Level: Other
School - Other: Oak Street ES
School Dist |
| 4 | Grade Level = Other | ✅ PASS | Other |
| 4 | School District 'Other' kept (C20 line, never-enrolled) | ✅ PASS |  |
| 5 | Student DB item created | ✅ PASS | 13762912695 |
| 5 | School loads normally | ✅ PASS | Washington-Liberty HS (W&L HS, formerly Washington Lee HS) |
| 5 | 'Referral (Word of Mouth)' in Legacy Note | ✅ PASS | Date Modified (Ontraport): 05/24/2023
Date Added (Ontraport): 10/04/2022
School District: Referral (Word of Mouth) |
| 5 | logged UNKNOWN_VALUE | ✅ PASS |  |
| 5 | District = school's district (rev 9 B2) — not the marketing value | ✅ PASS | APS |
| 6 | Student DB item created | ✅ PASS | 13762899321 |
| 6 | School loads normally | ✅ PASS | Yorktown HS |
| 6 | 'Sibling of Current / Past Student' in Legacy Note | ✅ PASS | Date Modified (Ontraport): 06/22/2023
Date Added (Ontraport): 10/05/2022
School District: Sibling of Current / Past Stud |
| 6 | logged UNKNOWN_VALUE | ✅ PASS |  |
| 6 | District = school's district (rev 9 B2) — not the marketing value | ✅ PASS | APS |
| 7 | family item created | ✅ PASS | 13762895149 |
| 7 | phone loaded only if Monday accepted it, else Legacy Note + INVALID_FORMAT | ✅ PASS | column='244942440528' · in note=False |
| 8 | family item created | ✅ PASS | 13762884880 |
| 8 | phone loaded only if Monday accepted it, else Legacy Note + INVALID_FORMAT | ✅ PASS | column='' · in note=True |
| 9 | item created with a fallback name | ✅ PASS | Contact 6142 |
| 9 | Email blank | ✅ PASS |  |
| 9 | placeholder email in Legacy Note | ✅ PASS | Date Modified (Ontraport): 10/02/2026
Email: <Contact's+E-mail> |
| 9 | logged INVALID_FORMAT | ✅ PASS |  |
| 10 | 'Distric' → D.C. (B1 Primary State rule) | ✅ PASS | D.C. |
| 11 | Zip '9959' → '09959' | ✅ PASS | 09959 |
| 12 | Composite Percentile = 99 | ✅ PASS | 99 |
| 12 | full text in Notes - Ac.SAT 1 | ✅ PASS | Submission2 by MSS 2/14/23 · Composite Percentile (Ontraport): 99th NRSP, 96th UP |
| 13 | column = first 1,900 chars + '… (full text in Updates)' | ✅ PASS | 1893 chars |
| 13 | full text posted as an Update | ✅ PASS | 2 update(s) |
| 14 | RAMP not loaded, other packages loaded | ✅ PASS | Month-to-month Guided Study Hall, Prepay (192 hours), Prepay (160 hours), Prepay (128 hours) |
| 14 | RAMP in Legacy Note | ✅ PASS |  |
| 14 | logged UNKNOWN_VALUE | ✅ PASS |  |
| 15 | offline: 'Directorâ€™s Office' repaired | ✅ PASS | Director’s Office |
| 15 | offline: email with 'Â' + hidden space cleaned and valid | ✅ PASS | 'jane@mail.com' |
| 15 | offline: phone '703-555-1234 x12' not a clean phone (→ Monday reject → Legacy Note) | ✅ PASS | ('703555123412', False) |
| 15 | offline: '_x000D_' removed from notes | ✅ PASS | a
b |
| 16 | offline: '2-30-2023' is not a date (→ blank + Legacy Note + INVALID_FORMAT) | ✅ PASS |  |
| 16 | offline: 'Hamm MS' → Dorothy Hamm MS | ✅ PASS | ('Dorothy Hamm MS (Hamm MS)', '') |
| all | no new label created (School, Grade, District, State, Source, Packages) | ✅ PASS | counts unchanged |
| all | every UNKNOWN_VALUE / INVALID_FORMAT value of these records is in a Legacy Note | ✅ PASS | all found |
| all | no API_ERROR for these records | ✅ PASS |  |

67 PASS · 0 FAIL
```

Issues logged in this run (69): UNKNOWN_VALUE 31 · EXCLUDED 28 · INVALID_FORMAT 9 · NOTES_NOT_SPLIT 1

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2049 | Grade Level | Longfellow MS | Grade Level: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2049 | School | FCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2049 | Grade Level | Longfellow MS | Grade Level: not a label |
| UNKNOWN_VALUE | Student Database | 2049 | School | FCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2049 | School District | Online (Google) | School District: not a label |
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2068 | Grade Level | Spring Hill ES | Grade Level: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2068 | School | FCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2068 | Grade Level | Spring Hill ES | Grade Level: not a label |
| UNKNOWN_VALUE | Student Database | 2068 | School | FCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2068 | School District | Online (Google) | School District: not a label |
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| INVALID_FORMAT | Leads Pipeline | 3807 | Primary Home Phone | na | C3: phone has no digits |
| INVALID_FORMAT | Leads Pipeline | 3807 | Secondary Home Phone | na | C3: phone has no digits |
| INVALID_FORMAT | Leads Pipeline | 3807 | Secondary Work Phone | na | C3: phone has no digits |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2048 | Grade Level | Washington-Liberty HS (Washington Lee HS, W&L HS) | Grade Level: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2048 | School | APS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | Grade Level | Washington-Liberty HS (Washington Lee HS, W&L HS) | Grade Level: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | School | APS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | School District | Referral (Friend) | School District: not a label |
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2069 | School | FCCPS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2069 | School | FCCPS | School: not a label |
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| UNKNOWN_VALUE | Leads Pipeline | 3849 | Planned Packages | YTS (128 hours) | Planned Packages: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3849 | Packages Recommended | YTS (128 hours) | Packages Recommended: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3849 | Packages Recommended | YTS (96 hours) | Packages Recommended: not a label |
| UNKNOWN_VALUE | Student Database | 2061 | School District | Referral (Word of Mouth) | School District: not a label |
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| UNKNOWN_VALUE | Student Database | 2062 | School District | Sibling of Current / Past Student | School District: not a label |
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| INVALID_FORMAT | Leads Pipeline | 24 | Primary Work Phone | Intl | C3: phone has no digits |
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| INVALID_FORMAT | Leads Pipeline | 3807 | Primary Home Phone | na | C3: phone has no digits |
| INVALID_FORMAT | Leads Pipeline | 3807 | Secondary Home Phone | na | C3: phone has no digits |
| INVALID_FORMAT | Leads Pipeline | 3807 | Secondary Work Phone | na | C3: phone has no digits |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2048 | Grade Level | Washington-Liberty HS (Washington Lee HS, W&L HS) | Grade Level: not a label |
| UNKNOWN_VALUE | Leads Pipeline — Subitems | 2048 | School | APS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | Grade Level | Washington-Liberty HS (Washington Lee HS, W&L HS) | Grade Level: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | School | APS | School: not a label |
| UNKNOWN_VALUE | Student Database | 2048 | School District | Referral (Friend) | School District: not a label |
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| INVALID_FORMAT | Contacts | 6142 | Item Name (Guardian Name) |  | B1 #1: no Name / First / Last Name and no student → item name fallback 'Contact 6142' (ask Bilal) |
| INVALID_FORMAT | Leads Pipeline | 6142 | Email | <Contact's+E-mail> | C25: not a valid email |
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| NOTES_NOT_SPLIT | Pipelines | 368 |  |  | 1/2/2/2 parts |
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| UNKNOWN_VALUE | Leads Pipeline | 3866 | Planned Packages | YTS (320 hours) | Planned Packages: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3866 | Planned Packages | YTS (256 hours) | Planned Packages: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3866 | Packages Recommended | Month-to-month Robust Academic Mentorship Program (RAMP) | Packages Recommended: not a label |
| UNKNOWN_VALUE | Leads Pipeline | 3866 | Packages Recommended | YTS (256 hours) | Packages Recommended: not a label |

## 12/10/2026 21:58:02 — verify_load.py --records Students:2049

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2049`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:58:11 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 21:58:12 — verify_load.py --records Students:2068

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2068`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:58:22 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 21:58:24 — verify_load.py --records Students:2048

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2048`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:58:34 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 21:58:36 — verify_load.py --records Students:2069

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2069`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:58:44 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 21:58:45 — verify_load.py --records Students:2061

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2061`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:58:52 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 1 Student DB · 1 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Family Database              ok       9
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
  Student Database             ok       93
```

## 12/10/2026 21:58:54 — verify_load.py --records Students:2062

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2062`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:59:03 · status: **OK**

Output:

```
Plan: 1 Leads items · 2 subitems · 2 Student DB · 1 Family DB · 0 Test Scores · 1 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  College Planning             ok       53
  Family Database              ok       9
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       34
  Student Database             ok       186
```

## 12/10/2026 21:59:04 — verify_load.py --records Contacts:24

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Contacts:24`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:59:13 · status: **OK**

Output:

```
Plan: 1 Leads items · 2 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       34
```

## 12/10/2026 21:59:14 — verify_load.py --records Contacts:3807

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Contacts:3807`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:59:21 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 21:59:22 — verify_load.py --records Contacts:6142

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Contacts:6142`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:59:30 · status: **OK**

Output:

```
Plan: 1 Leads items · 0 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
```

## 12/10/2026 21:59:32 — verify_load.py --records Contacts:1844

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Contacts:1844`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:59:42 · status: **OK**

Output:

```
Plan: 1 Leads items · 0 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
```

## 12/10/2026 21:59:43 — verify_load.py --records Contacts:5610

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Contacts:5610`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 21:59:50 · status: **OK**

Output:

```
Plan: 1 Leads items · 0 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
```

## 12/10/2026 21:59:51 — verify_load.py --records Students:1715

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:1715`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:00:00 · status: **OK**

Output:

```
Plan: 1 Leads items · 2 subitems · 2 Student DB · 1 Family DB · 1 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Family Database              ok       9
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       34
  Student Database             ok       186
  Test Scores                  ok       143
```

## 12/10/2026 22:00:02 — verify_load.py --records Students:2607

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2607`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:00:10 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 22:00:11 — verify_load.py --records Pipelines:674

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Pipelines:674`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:00:19 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 1 Student DB · 1 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Family Database              ok       9
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
  Student Database             ok       93
```

## 12/10/2026 21:57:59 — test_cases.py --check-only — data mismatch / rule-breaking cases

- Command: `python Data_Migration/tools/test_cases.py --check-only`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:01:02 · status: **OK**

Output:

```
elines:674 | Leads Pipeline | 3866 | 13762944662 | 131 | 76 | — |
| Pipelines:674 | Leads Pipeline — Subitems | 2080 | 13762931486 | 17 | 11 | — |
| Pipelines:674 | Student Database | 2080 | 13762957974 | 93 | 37 | — |

| Case | Check | Result | Monday / detail |
|---|---|---|---|
| 1 | subitem created | ✅ PASS | 13762891125 |
| 1 | School blank | ✅ PASS |  |
| 1 | Grade Level blank | ✅ PASS |  |
| 1 | 'FCPS' in Legacy Note | ✅ PASS | Grade Level: Longfellow MS
School Name: FCPS
First Name: Violet
Last Name: Zimmitti
Student Email Opt-In: Single Opt-in
 |
| 1 | 'FCPS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 1 | 'Longfellow MS' in Legacy Note | ✅ PASS | Grade Level: Longfellow MS
School Name: FCPS
First Name: Violet
Last Name: Zimmitti
Student Email Opt-In: Single Opt-in
 |
| 1 | 'Longfellow MS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 1 | 'Online (Google)' in Legacy Note | ✅ PASS | Grade Level: Longfellow MS
School Name: FCPS
First Name: Violet
Last Name: Zimmitti
Student Email Opt-In: Single Opt-in
 |
| 1 | 'Online (Google)' logged UNKNOWN_VALUE | ✅ PASS |  |
| 2 | subitem created | ✅ PASS | 13762907664 |
| 2 | School blank | ✅ PASS |  |
| 2 | Grade Level blank | ✅ PASS |  |
| 2 | 'FCPS' in Legacy Note | ✅ PASS | Grade Level: Spring Hill ES
School Name: FCPS
First Name: Talya
Last Name: Voit
Student Email Opt-In: Single Opt-in
Stud |
| 2 | 'FCPS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 2 | 'Spring Hill ES' in Legacy Note | ✅ PASS | Grade Level: Spring Hill ES
School Name: FCPS
First Name: Talya
Last Name: Voit
Student Email Opt-In: Single Opt-in
Stud |
| 2 | 'Spring Hill ES' logged UNKNOWN_VALUE | ✅ PASS |  |
| 2 | 'Online (Google)' in Legacy Note | ✅ PASS | Grade Level: Spring Hill ES
School Name: FCPS
First Name: Talya
Last Name: Voit
Student Email Opt-In: Single Opt-in
Stud |
| 2 | 'Online (Google)' logged UNKNOWN_VALUE | ✅ PASS |  |
| 3 | subitem created | ✅ PASS | 13762902541 |
| 3 | School blank | ✅ PASS |  |
| 3 | Grade Level blank | ✅ PASS |  |
| 3 | 'APS' in Legacy Note | ✅ PASS | Grade Level: Washington-Liberty HS (Washington Lee HS, W&L HS)
School Name: APS
First Name: Grace
Last Name: Kane
Studen |
| 3 | 'APS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 3 | 'Washington-Liberty HS' in Legacy Note | ✅ PASS | Grade Level: Washington-Liberty HS (Washington Lee HS, W&L HS)
School Name: APS
First Name: Grace
Last Name: Kane
Studen |
| 3 | 'Washington-Liberty HS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 3 | 'Referral (Friend)' in Legacy Note | ✅ PASS | Grade Level: Washington-Liberty HS (Washington Lee HS, W&L HS)
School Name: APS
First Name: Grace
Last Name: Kane
Studen |
| 3 | 'Referral (Friend)' logged UNKNOWN_VALUE | ✅ PASS |  |
| 4 | School blank | ✅ PASS |  |
| 4 | 'FCCPS' in Legacy Note | ✅ PASS | School Name: FCCPS
First Name: Carolina
Last Name: Ferguson
Grade Level: Other
School - Other: Oak Street ES
School Dist |
| 4 | Grade Level = Other | ✅ PASS | Other |
| 4 | School District 'Other' kept (C20 line, never-enrolled) | ✅ PASS |  |
| 5 | Student DB item created | ✅ PASS | 13762912695 |
| 5 | School loads normally | ✅ PASS | Washington-Liberty HS (W&L HS, formerly Washington Lee HS) |
| 5 | 'Referral (Word of Mouth)' in Legacy Note | ✅ PASS | Date Modified (Ontraport): 05/24/2023
Date Added (Ontraport): 10/04/2022
School District: Referral (Word of Mouth) |
| 5 | logged UNKNOWN_VALUE | ✅ PASS |  |
| 5 | District = school's district (rev 9 B2) — not the marketing value | ✅ PASS | APS |
| 6 | Student DB item created | ✅ PASS | 13762899321 |
| 6 | School loads normally | ✅ PASS | Yorktown HS |
| 6 | 'Sibling of Current / Past Student' in Legacy Note | ✅ PASS | Date Modified (Ontraport): 06/22/2023
Date Added (Ontraport): 10/05/2022
School District: Sibling of Current / Past Stud |
| 6 | logged UNKNOWN_VALUE | ✅ PASS |  |
| 6 | District = school's district (rev 9 B2) — not the marketing value | ✅ PASS | APS |
| 7 | family item created | ✅ PASS | 13762895149 |
| 7 | phone loaded only if Monday accepted it, else Legacy Note + INVALID_FORMAT | ✅ PASS | column='244942440528' · in note=False |
| 8 | family item created | ✅ PASS | 13762884880 |
| 8 | phone loaded only if Monday accepted it, else Legacy Note + INVALID_FORMAT | ✅ PASS | column='' · in note=True |
| 9 | item created with a fallback name | ✅ PASS | Contact 6142 |
| 9 | Email blank | ✅ PASS |  |
| 9 | placeholder email in Legacy Note | ✅ PASS | Date Modified (Ontraport): 10/02/2026
Email: <Contact's+E-mail> |
| 9 | logged INVALID_FORMAT | ✅ PASS |  |
| 10 | 'Distric' → D.C. (B1 Primary State rule) | ✅ PASS | D.C. |
| 11 | Zip '9959' → '09959' | ✅ PASS | 09959 |
| 12 | Composite Percentile = 99 | ✅ PASS | 99 |
| 12 | full text in Notes - Ac.SAT 1 | ✅ PASS | Submission2 by MSS 2/14/23 · Composite Percentile (Ontraport): 99th NRSP, 96th UP |
| 13 | column = first 1,900 chars + '… (full text in Updates)' | ✅ PASS | 1893 chars |
| 13 | full text posted as an Update | ✅ PASS | 2 update(s) |
| 14 | RAMP not loaded, other packages loaded | ✅ PASS | Month-to-month Guided Study Hall, Prepay (192 hours), Prepay (160 hours), Prepay (128 hours) |
| 14 | RAMP in Legacy Note | ✅ PASS |  |
| 14 | logged UNKNOWN_VALUE | ✅ PASS |  |
| 15 | offline: 'Directorâ€™s Office' repaired | ✅ PASS | Director’s Office |
| 15 | offline: email with 'Â' + hidden space cleaned and valid | ✅ PASS | 'jane@mail.com' |
| 15 | offline: phone '703-555-1234 x12' not a clean phone (→ Monday reject → Legacy Note) | ✅ PASS | ('703555123412', False) |
| 15 | offline: '_x000D_' removed from notes | ✅ PASS | a
b |
| 16 | offline: '2-30-2023' is not a date (→ blank + Legacy Note + INVALID_FORMAT) | ✅ PASS |  |
| 16 | offline: 'Hamm MS' → Dorothy Hamm MS | ✅ PASS | ('Dorothy Hamm MS (Hamm MS)', '') |
| all | no new label created (School, Grade, District, State, Source, Packages) | ✅ PASS | counts unchanged |
| all | every UNKNOWN_VALUE / INVALID_FORMAT value of these records is in a Legacy Note | ✅ PASS | all found |
| all | no API_ERROR for these records | ❌ FAIL |  |

66 PASS · 1 FAIL
```

## 12/10/2026 22:01:41 — verify_load.py --records Students:2049

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2049`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:01:48 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 22:01:50 — verify_load.py --records Students:2068

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2068`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:01:57 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 22:01:58 — verify_load.py --records Students:2048

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2048`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:02:05 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 22:02:06 — verify_load.py --records Students:2069

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2069`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:02:13 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 22:02:15 — verify_load.py --records Students:2061

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2061`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:02:23 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 1 Student DB · 1 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Family Database              ok       9
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
  Student Database             ok       93
```

## 12/10/2026 22:02:25 — verify_load.py --records Students:2062

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2062`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:02:35 · status: **OK**

Output:

```
Plan: 1 Leads items · 2 subitems · 2 Student DB · 1 Family DB · 0 Test Scores · 1 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  College Planning             ok       53
  Family Database              ok       9
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       34
  Student Database             ok       186
```

## 12/10/2026 22:02:36 — verify_load.py --records Contacts:24

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Contacts:24`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:02:45 · status: **OK**

Output:

```
Plan: 1 Leads items · 2 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       34
```

## 12/10/2026 22:02:46 — verify_load.py --records Contacts:3807

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Contacts:3807`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:02:55 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 22:02:56 — verify_load.py --records Contacts:6142

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Contacts:6142`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:03:03 · status: **OK**

Output:

```
Plan: 1 Leads items · 0 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
```

## 12/10/2026 22:03:04 — verify_load.py --records Contacts:1844

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Contacts:1844`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:03:14 · status: **OK**

Output:

```
Plan: 1 Leads items · 0 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
```

## 12/10/2026 22:03:16 — verify_load.py --records Contacts:5610

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Contacts:5610`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:03:23 · status: **OK**

Output:

```
Plan: 1 Leads items · 0 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
```

## 12/10/2026 22:03:25 — verify_load.py --records Students:1715

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:1715`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:03:32 · status: **OK**

Output:

```
Plan: 1 Leads items · 2 subitems · 2 Student DB · 1 Family DB · 1 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Family Database              ok       9
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       34
  Student Database             ok       186
  Test Scores                  ok       143
```

## 12/10/2026 22:03:33 — verify_load.py --records Students:2607

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Students:2607`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:03:40 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 0 Student DB · 0 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
```

## 12/10/2026 22:03:41 — verify_load.py --records Pipelines:674

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Pipelines:674`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:03:50 · status: **OK**

Output:

```
Plan: 1 Leads items · 1 subitems · 1 Student DB · 1 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Family Database              ok       9
  Leads Pipeline               ok       131
  Leads Pipeline — Subitems    ok       17
  Student Database             ok       93
```

## 12/10/2026 22:01:38 — test_cases.py --check-only — data mismatch / rule-breaking cases

- Command: `python Data_Migration/tools/test_cases.py --check-only`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:04:21 · status: **OK**

Output:

```
elines:674 | Leads Pipeline | 3866 | 13762944662 | 131 | 76 | — |
| Pipelines:674 | Leads Pipeline — Subitems | 2080 | 13762931486 | 17 | 11 | — |
| Pipelines:674 | Student Database | 2080 | 13762957974 | 93 | 37 | — |

| Case | Check | Result | Monday / detail |
|---|---|---|---|
| 1 | subitem created | ✅ PASS | 13762891125 |
| 1 | School blank | ✅ PASS |  |
| 1 | Grade Level blank | ✅ PASS |  |
| 1 | 'FCPS' in Legacy Note | ✅ PASS | Grade Level: Longfellow MS
School Name: FCPS
First Name: Violet
Last Name: Zimmitti
Student Email Opt-In: Single Opt-in
 |
| 1 | 'FCPS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 1 | 'Longfellow MS' in Legacy Note | ✅ PASS | Grade Level: Longfellow MS
School Name: FCPS
First Name: Violet
Last Name: Zimmitti
Student Email Opt-In: Single Opt-in
 |
| 1 | 'Longfellow MS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 1 | 'Online (Google)' in Legacy Note | ✅ PASS | Grade Level: Longfellow MS
School Name: FCPS
First Name: Violet
Last Name: Zimmitti
Student Email Opt-In: Single Opt-in
 |
| 1 | 'Online (Google)' logged UNKNOWN_VALUE | ✅ PASS |  |
| 2 | subitem created | ✅ PASS | 13762907664 |
| 2 | School blank | ✅ PASS |  |
| 2 | Grade Level blank | ✅ PASS |  |
| 2 | 'FCPS' in Legacy Note | ✅ PASS | Grade Level: Spring Hill ES
School Name: FCPS
First Name: Talya
Last Name: Voit
Student Email Opt-In: Single Opt-in
Stud |
| 2 | 'FCPS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 2 | 'Spring Hill ES' in Legacy Note | ✅ PASS | Grade Level: Spring Hill ES
School Name: FCPS
First Name: Talya
Last Name: Voit
Student Email Opt-In: Single Opt-in
Stud |
| 2 | 'Spring Hill ES' logged UNKNOWN_VALUE | ✅ PASS |  |
| 2 | 'Online (Google)' in Legacy Note | ✅ PASS | Grade Level: Spring Hill ES
School Name: FCPS
First Name: Talya
Last Name: Voit
Student Email Opt-In: Single Opt-in
Stud |
| 2 | 'Online (Google)' logged UNKNOWN_VALUE | ✅ PASS |  |
| 3 | subitem created | ✅ PASS | 13762902541 |
| 3 | School blank | ✅ PASS |  |
| 3 | Grade Level blank | ✅ PASS |  |
| 3 | 'APS' in Legacy Note | ✅ PASS | Grade Level: Washington-Liberty HS (Washington Lee HS, W&L HS)
School Name: APS
First Name: Grace
Last Name: Kane
Studen |
| 3 | 'APS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 3 | 'Washington-Liberty HS' in Legacy Note | ✅ PASS | Grade Level: Washington-Liberty HS (Washington Lee HS, W&L HS)
School Name: APS
First Name: Grace
Last Name: Kane
Studen |
| 3 | 'Washington-Liberty HS' logged UNKNOWN_VALUE | ✅ PASS |  |
| 3 | 'Referral (Friend)' in Legacy Note | ✅ PASS | Grade Level: Washington-Liberty HS (Washington Lee HS, W&L HS)
School Name: APS
First Name: Grace
Last Name: Kane
Studen |
| 3 | 'Referral (Friend)' logged UNKNOWN_VALUE | ✅ PASS |  |
| 4 | School blank | ✅ PASS |  |
| 4 | 'FCCPS' in Legacy Note | ✅ PASS | School Name: FCCPS
First Name: Carolina
Last Name: Ferguson
Grade Level: Other
School - Other: Oak Street ES
School Dist |
| 4 | Grade Level = Other | ✅ PASS | Other |
| 4 | School District 'Other' kept (C20 line, never-enrolled) | ✅ PASS |  |
| 5 | Student DB item created | ✅ PASS | 13762912695 |
| 5 | School loads normally | ✅ PASS | Washington-Liberty HS (W&L HS, formerly Washington Lee HS) |
| 5 | 'Referral (Word of Mouth)' in Legacy Note | ✅ PASS | Date Modified (Ontraport): 05/24/2023
Date Added (Ontraport): 10/04/2022
School District: Referral (Word of Mouth) |
| 5 | logged UNKNOWN_VALUE | ✅ PASS |  |
| 5 | District = school's district (rev 9 B2) — not the marketing value | ✅ PASS | APS |
| 6 | Student DB item created | ✅ PASS | 13762899321 |
| 6 | School loads normally | ✅ PASS | Yorktown HS |
| 6 | 'Sibling of Current / Past Student' in Legacy Note | ✅ PASS | Date Modified (Ontraport): 06/22/2023
Date Added (Ontraport): 10/05/2022
School District: Sibling of Current / Past Stud |
| 6 | logged UNKNOWN_VALUE | ✅ PASS |  |
| 6 | District = school's district (rev 9 B2) — not the marketing value | ✅ PASS | APS |
| 7 | family item created | ✅ PASS | 13762895149 |
| 7 | phone loaded only if Monday accepted it, else Legacy Note + INVALID_FORMAT | ✅ PASS | column='244942440528' · in note=False |
| 8 | family item created | ✅ PASS | 13762884880 |
| 8 | phone loaded only if Monday accepted it, else Legacy Note + INVALID_FORMAT | ✅ PASS | column='' · in note=True |
| 9 | item created with a fallback name | ✅ PASS | Contact 6142 |
| 9 | Email blank | ✅ PASS |  |
| 9 | placeholder email in Legacy Note | ✅ PASS | Date Modified (Ontraport): 10/02/2026
Email: <Contact's+E-mail> |
| 9 | logged INVALID_FORMAT | ✅ PASS |  |
| 10 | 'Distric' → D.C. (B1 Primary State rule) | ✅ PASS | D.C. |
| 11 | Zip '9959' → '09959' | ✅ PASS | 09959 |
| 12 | Composite Percentile = 99 | ✅ PASS | 99 |
| 12 | full text in Notes - Ac.SAT 1 | ✅ PASS | Submission2 by MSS 2/14/23 · Composite Percentile (Ontraport): 99th NRSP, 96th UP |
| 13 | column = first 1,900 chars + '… (full text in Updates)' | ✅ PASS | 1893 chars |
| 13 | full text posted as an Update | ✅ PASS | 2 update(s) |
| 14 | RAMP not loaded, other packages loaded | ✅ PASS | Month-to-month Guided Study Hall, Prepay (192 hours), Prepay (160 hours), Prepay (128 hours) |
| 14 | RAMP in Legacy Note | ✅ PASS |  |
| 14 | logged UNKNOWN_VALUE | ✅ PASS |  |
| 15 | offline: 'Directorâ€™s Office' repaired | ✅ PASS | Director’s Office |
| 15 | offline: email with 'Â' + hidden space cleaned and valid | ✅ PASS | 'jane@mail.com' |
| 15 | offline: phone '703-555-1234 x12' not a clean phone (→ Monday reject → Legacy Note) | ✅ PASS | ('703555123412', False) |
| 15 | offline: '_x000D_' removed from notes | ✅ PASS | a
b |
| 16 | offline: '2-30-2023' is not a date (→ blank + Legacy Note + INVALID_FORMAT) | ✅ PASS |  |
| 16 | offline: 'Hamm MS' → Dorothy Hamm MS | ✅ PASS | ('Dorothy Hamm MS (Hamm MS)', '') |
| all | no new label created (School, Grade, District, State, Source, Packages) | ✅ PASS | counts unchanged |
| all | every UNKNOWN_VALUE / INVALID_FORMAT value of these records is in a Legacy Note | ✅ PASS | all found |
| all | no API_ERROR for these records | ✅ PASS |  |

67 PASS · 0 FAIL
```

## 12/10/2026 22:23:24 — pipeline.py 

- Command: `python Data_Migration/tools/pipeline.py`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 22:23:58 · status: **OK**

Output:

```
===== 1. column schema =====
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\.claude\schema  (11 schema files)
 

===== 2. schema check (data mismatch filter) =====
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\schema_check  53 flagged cells · COLUMN_MISMATCH 53 · in Monday: 13
 

===== 5. MIGRATED_ITEMS.md =====
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\MIGRATED_ITEMS.md  (38 new items of 14 test records, 445 items in all)
 

Pipeline done → MIGRATED_ITEMS.md · .claude/schema/ · Data_Migration/output/schema_check/
```

## 12/10/2026 23:24:14 — migrate.py --records Contacts:412,Contacts:5130,Contacts:415,Contacts:5122,Contacts:5058,Contacts:5181,Contacts:4917,Contacts:5109,Contacts:5184,Contacts:4028 --allow-missing-headers --yes

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\migrate.py --records Contacts:412,Contacts:5130,Contacts:415,Contacts:5122,Contacts:5058,Contacts:5181,Contacts:4917,Contacts:5109,Contacts:5184,Contacts:4028 --allow-missing-headers --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 23:26:30 · status: **OK**

Output:

```
⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers: Students: Application 1, Application 2, Application 3, Application 4, Application 5, Application 6, Application 7, Application 8, Application 9, Application 10
Plan: 10 Leads items · 11 subitems · 11 Student DB · 10 Family DB · 0 Test Scores · 0 College Planning
L1 Leads items done
L2 subitems done
L3 Student Database done
L4 Family Database done
L5 Test Scores / College Planning done
L6 links done (32)
L7 Updates done (3)
API calls: {'create': 42, 'links': 2, 'updates': 1}

Sample → D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\sample_coverage.csv
  Contacts rows: 10 · Pipelines rows: 0 · Students rows: 11
  Stage groups: {'Enrolled': 10}
  C17 rows: {15: 10} | row 19: 0
  Student Status: {'Graduate': 8, 'Past Student': 3}
  Student DB groups: {'Graduate': 8, 'Inactive': 3}
  Family DB groups: {'Inactive': 10}
  Edge cases: {}
```

Issues logged in this run (3): EXCLUDED 2 · NOTES_NOT_SPLIT 1

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| NOTES_NOT_SPLIT | Students | 641 |  |  | 2/3/3/3 parts |

## 12/10/2026 23:26:31 — verify_load.py --records Contacts:412,Contacts:5130,Contacts:415,Contacts:5122,Contacts:5058,Contacts:5181,Contacts:4917,Contacts:5109,Contacts:5184,Contacts:4028

- Command: `python D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\tools\verify_load.py --records Contacts:412,Contacts:5130,Contacts:415,Contacts:5122,Contacts:5058,Contacts:5181,Contacts:4917,Contacts:5109,Contacts:5184,Contacts:4028`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 23:26:41 · status: **OK**

Output:

```
Plan: 10 Leads items · 11 subitems · 11 Student DB · 10 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Family Database              ok       90
  Leads Pipeline               ok       1310
  Leads Pipeline — Subitems    ok       187
  Student Database             ok       1023
```

## 12/10/2026 23:23:58 — pipeline.py --load --records Contacts:412,Contacts:5130,Contacts:415,Contacts:5122,Contacts:5058,Contacts:5181,Contacts:4917,Contacts:5109,Contacts:5184,Contacts:4028 --allow-missing-headers --yes

- Command: `python Data_Migration/tools/pipeline.py --load --records Contacts:412,Contacts:5130,Contacts:415,Contacts:5122,Contacts:5058,Contacts:5181,Contacts:4917,Contacts:5109,Contacts:5184,Contacts:4028 --allow-missing-headers --yes`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 23:27:03 · status: **OK**

Output:

```
===== 1. column schema =====
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\.claude\schema  (11 schema files)
 

===== 2. schema check (data mismatch filter) =====
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\schema_check  53 flagged cells · COLUMN_MISMATCH 53 · in Monday: 13
 

===== 3. load into Monday =====
⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers: Students: Application 1, Application 2, Application 3, Application 4, Application 5, Application 6, Application 7, Application 8, Application 9, Application 10
Plan: 10 Leads items · 11 subitems · 11 Student DB · 10 Family DB · 0 Test Scores · 0 College Planning
L1 Leads items done
L2 subitems done
L3 Student Database done
L4 Family Database done
L5 Test Scores / College Planning done
L6 links done (32)
L7 Updates done (3)
API calls: {'create': 42, 'links': 2, 'updates': 1}

Sample → D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\sample_coverage.csv
  Contacts rows: 10 · Pipelines rows: 0 · Students rows: 11
  Stage groups: {'Enrolled': 10}
  C17 rows: {15: 10} | row 19: 0
  Student Status: {'Graduate': 8, 'Past Student': 3}
  Student DB groups: {'Graduate': 8, 'Inactive': 3}
  Family DB groups: {'Inactive': 10}
  Edge cases: {}
 

===== 4. read back + compare =====
Plan: 10 Leads items · 11 subitems · 11 Student DB · 10 Family DB · 0 Test Scores · 0 College Planning
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\verify_report.csv
  Family Database              ok       90
  Leads Pipeline               ok       1310
  Leads Pipeline — Subitems    ok       187
  Student Database             ok       1023
 

===== 5. MIGRATED_ITEMS.md =====
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\MIGRATED_ITEMS.md  (38 new items of 14 test records, 487 items in all)
 

Pipeline done → MIGRATED_ITEMS.md · .claude/schema/ · Data_Migration/output/schema_check/
```

Issues logged in this run (3): EXCLUDED 2 · NOTES_NOT_SPLIT 1

| Issue | File | Ontraport ID | Field | Value | Detail |
|---|---|---|---|---|---|
| EXCLUDED | Contacts | 3961 |  |  | C18: Partner record — not migrated |
| EXCLUDED | Contacts | 4938 |  |  | C18: Partner record — not migrated |
| NOTES_NOT_SPLIT | Students | 641 |  |  | 2/3/3/3 parts |

## 12/11/2026 20:11:15 — pipeline.py 

- Command: `python Data_Migration/tools/pipeline.py`
- Environment: TEST · input: Contacts = `Contacts\output\Stage_4\Cleaned_Data.csv`, Pipelines = `Pipeline\output\Stage_4\Cleaned_Data.csv`, Students = `Students\output\Stage_4\Cleaned_Data.csv`
- Finished: 20:12:41 · status: **OK**

Output:

```
===== 0. board structure vs guide =====
❌ Leads Pipeline                 1 problems    0 warnings
✅ Leads Pipeline — Subitems      0 problems    0 warnings
❌ Student Database               1 problems    0 warnings
❌ Family Database                1 problems    0 warnings
❌ Test Scores                    1 problems    0 warnings
❌ College Planning               1 problems    0 warnings
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\STRUCTURE_VERIFICATION.md
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\structure_check\columns.csv
 

===== 1. column schema =====
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\.claude\schema  (11 schema files)
 

===== 2. schema check (data mismatch filter) =====
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\Data_Migration\output\schema_check  53 flagged cells · COLUMN_MISMATCH 53 · in Monday: 13
 

===== 5. MIGRATED_ITEMS.md =====
→ D:\Proto_Project\TC\Data_Werging_and_Feltering\Get_Data(Exported_Files).v2\MIGRATED_ITEMS.md  (38 new items of 14 test records, 487 items in all)
 

Pipeline done → STRUCTURE_VERIFICATION.md · MIGRATED_ITEMS.md · .claude/schema/ · Data_Migration/output/schema_check/
```
