# Data facts and findings (verified on the real data)

Last verified: **2026-11-24** on `Data_Cleaning/*/output/Stage_4/Cleaned_Data.csv`.

## ⚠ Our data is the migration input — other counts are reference only
Migrate OUR updated data cleaned through Data_Cleaning Step 3 (user decision). The guide's October
counts and the chat summary's counts are for orientation only; never treat a difference as an error.

## Current cleaned data vs guide (October) numbers — reference
| File | Raw export rows | After notes merge (cleaned) | Guide Oct | Guide chat summary (new full export) |
|---|---|---|---|---|
| Contacts | 2,743 | 2,474 | 2,434 | 2,739 rows / 2,470 unique |
| Pipelines | 1,958 | 1,550 | 1,518 | 1,954 / 1,546 |
| Students | 2,734 | 2,404 | 2,377 | 2,732 / 2,402 |
Record IDs are unique after Stage 2 (notes merge).

## Family building (core/families.py) on the cleaned data — matches the guide
- Partners excluded (C18): Contact IDs 3961, 4938.
- Orphans (C19): 25 pipelines + 22 students (all have family number 0: `0:   () - Added 0`).
- Families with several pipelines: 52 (guide ≈51). Families with students: 1,801.

## Formats seen in the exports (CSV, not Excel)
- Dates are text: `M-D-YYYY` or `M-D-YYYY hh:mm AM (EST|EDT)`. Only Unix: Contacts 'Date Added (Unix)'.
- Calendly: 'Date/Time : 2/06/2023 12PM' and 'Date/Time :12:00pm - Wednesday, February 15, 2023'.
- Phones: '+1…', '(703) 555-1234', '703.555.1234', some with a line break inside.
- Zip: mostly 5 digits; some 'NNNNN-NNNN', 4-digit, and '[zip]22207' (placeholder glued on).

## Column coverage (guide B1–B5 sources vs our data)
- 609 distinct Ontraport source columns referenced by B1–B5; all present in the raw exports
  (photo consent headers use curly ’ — the guide's final version matches).
- Students 'Application 1–10' exist in the raw export (0 filled today) but were DROPPED by
  Data_Cleaning Stage 1 because the client keep-list `students.csv` says 'Admission Type 1–10'
  (which does not exist). The guide's correct filter is **tab 6** headers (chat summary §2).
- Other keep-list gaps named in the chat summary: Contacts 'Contact Tags', 'Value 1–5',
  'Family goals', Contacts notes columns.

## Placeholders (Data_Cleaning Stage 4, flag-only)
Ontraport merge tags `[add1] [add2] [zip] [firstname2] [lastname2] [sms2]` flagged
(Contacts 110 cells, Pipelines 126, Students 98). The guide has NO rule to remove them
('Load as it is'); decide with Bilal before LIVE.

## Notes separators — MISMATCH with the guide
Guide: use the SAME separator in all 3 files (e.g. exactly 23 dashes).
Data_Cleaning Stage 2 today: Contacts 20 dashes, Pipeline 23, Students '\n' + 15 dashes + '\n'.
`config.NOTE_SEPARATOR` mirrors the current values; aligning cleaning to 23 dashes everywhere is a task.

## Relationships (see Data_Migration/RelationShip.md)
Students/Pipelines 'Primary Contact' = '<Contact ID>: Name (email) - Added <unix>'.
'Primary Contact …' / 'Secondary Contact …' fields on Students/Pipelines are copies of the
Contact's guardian 1/2 (100% match on emails) → rule C8.

## 09 Dec 2026 — offline staging with guide rev 9 (tools/stage_all.py)
- Items: Leads 2,519 · Subitems 2,404 · Student DB 1,228 · Family DB 910 · Test Scores 13 (= guide) · College 46 (= guide).
- C23 Student Stage ≈ October expectation: Enrolled 1,228 · Dead 845 · Lead 147 · Inquiry Completed 89 · RM Completed 44 ·
  Eval Scheduled 19 · RM Scheduled 17 · Inquiry Call Booked 12 · Eval Completed 2 · Maybe Later 1; STAGE_FALLBACK row 12 = 22,
  row 13 = 2 (= guide).
- C24: 1 percentile needs a Notes line (student 1715 Ac.SAT 1, '99th NRSP, 96th UP') = guide check 19.
- Check 20: no tab 7 NOT MIGRATED column holds a value. Leads groups (C17 rev 9): Enrolled 816 · Aged 788 · Dead 777.
- 10 Dec schema check (all Stage 4 records vs .claude/schema/): 53 cells hold another column's value, all in the
  Students 2048–2089 batch (+ Pipelines 703). 0 NOT_IN_SCHEMA values in the checked columns (School Name, Grade,
  District, State, Student/Family Status, Pipeline Stage/Status, Owner, Academic Coach) — the lists fit the data.
