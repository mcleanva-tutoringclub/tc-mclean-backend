# Migration rules — digest of the Developer Migration Guide (final, 24 Nov 2026)

Condensed for orientation. **The guide CSVs are the source of truth** — always re-read the exact row
before coding a column. Board columns + rules are also in each `Data_Migration/<Board>/model.py`.

## Boards (exact names) and what 1 item is
| Guide tab | Monday board | 1 item = | Groups (exact, in order) | Views (default first) | Cols |
|---|---|---|---|---|---|
| B1 | Leads Pipeline | 1 FAMILY = every Contacts row except 2 Partners (+ 'Family unknown' orphan items). Pipelines are MERGED into it (no pipeline board). | the 15 Stage labels: Lead · Inquiry Call Booked · Inquiry Completed · Evaluation Scheduled · Evaluation Completed – Results Meeting Not Yet Scheduled · Results Meeting Scheduled · Results Meeting Completed – Decision Pending · Onboarding · Enrolled · Maybe Later · Aged Prospect · Dead · Event Visitor · Needs Review · Partner (Partner empty) | Active Pipeline* · Follow-ups Due · Evaluations without Results Meeting · Emergency Info · Sales Details · Web Inquiries · Source Review · Needs Review · Partners · Legacy Info | 145 |
| B1b | Leads Pipeline SUBITEMS | 1 STUDENT = every Students row, under its family | none | shown inside Leads views | 20 |
| B2 | Student Database | student EVER enrolled (Student Status = Current Student / Past Student / Graduate) — 1,215 in Oct | Active · Paused · Inactive · Graduate | All Students* · Active Students · Watchlist · Health & Learning · Enrollment History · Test Prep · College Planning · Legacy Info | 133 |
| B3 | Family Database | family with ≥1 Student Database item | Active · Paused · Inactive · Refunded · Do Not Pursue | All Families* · Active Families · Acknowledgements · Emergency Info · Legacy Info | 53 |
| B4 | Test Scores | student with ANY test value (13 in Oct; 3 never enrolled) | Students | All Tests* · SAT · ACT · PSAT | 177 |
| B5 | College Planning | student with ANY college value (46 in Oct) | Students | All* · Colleges Applied To · College Offers · Scholarship Offers | 61 |
`*` = default view = renamed Main Table. Hidden columns (Settings 'Hidden') appear only in 'Legacy Info'.
Locked mirrors (B2, 'Lock (view-only)'): restrict editing to board owners.

## HOW values (B tabs column 4)
COPY (after C1–C11) · MAP (to label) · MERGE (several sources → one) · CALCULATE · GENERATE (new ID) ·
LINK (connect boards, written in step L6) · MIRROR / FORMULA (set up only, never written) ·
UPDATES (notes → Updates, C16) · LEGACY NOTE (C15, lines from tab 7) · EMPTY (create column, load nothing).

## Common rules (tab 4)
- C1 read every column as TEXT. C2 tidy (trim, remove `_x000D_`, nbsp→space, repair `â€™`→`’`).
- C3 phones: digits only; 10 → +1…; 11 starting 1 → +…; else as is (rejected → Legacy Note + INVALID_FORMAT).
- C4 dates → YYYY-MM-DD, date only; text 'M-D-YYYY hh:mm AM (EDT)'; Unix only Contacts 'Date Added (Unix)' (America/New_York).
- C5 bulk-import dates: Contacts/Students 'Date Added' 2021-05-10 / 2021-05-17; Pipelines 'Date Added' 2022-04-07 (only where a rule mentions C5).
- C6 Calendly date: first line after 'Date/Time :' — 'M/D/YYYY' or 'Monthname D, YYYY'.
- C7 RECORD IDs: Contacts 'Contact ID', Pipelines 'ID', Students 'ID' (never 'Unique ID').
  FAMILY NUMBER = number before first ':' in 'Primary Contact' (Pipelines/Students). 0 / unknown → orphan.
- C8 family copies (Primary/Secondary/Family … on Pipelines/Students): Contact value wins; copies only fill blanks (Pipelines first, then Students); both filled & different → keep Contact, log CONFLICT.
- C9 several pipelines → ONE Leads item; latest = latest 'Date & Time Initiated' (else 'Date Added'); values from latest, else next latest with a value.
- C10 checkbox checked only for 'Yes'/'Y'; Yes/No status columns copy 'Yes'/'No'.
- C11 split multi-choice on commas OUTSIDE ( ); trim; dedupe. ('Desired Start Automation…' uses '; ').
- C12 labels: case-insensitive match; columns with 'plus any other value'/'every distinct value' → create those labels BEFORE loading; else blank + Legacy Note '<field>: <value>' + UNKNOWN_VALUE.
- C13 People: only Monday users (user list from Bilal; tab 9 not used). 'Michelle Scott'/'Michelle' = Michelle. Others → empty (kept in '(Legacy)' column / Legacy Note). TEST: all People empty.
- C14 IDs: Account 'A-000001…' per Leads item ordered by 'Lead Created Date' (tie → lower Contact ID; Family unknown after others same date, lower ID first). Student 'S-000001…' per Student DB item ordered by 'Enrolled' (else 'First Day', else last; tie → lower Students 'ID'). Never change once loaded.
- C15 Legacy Note: one line per non-blank '<Label>: <value>' in tab 7 order.
- C16 Notes → Updates: split 'All Notes' + 'Note Author' + 'Note Created Date' + 'Note Type' on the separator; equal part counts → one Update per note with header '[10 Jun 2025 · Author · Type]'; else whole cell as ONE Update '[Ontraport notes]' + NOTES_NOT_SPLIT. Notes table: MCL Imported Notes always; TCM … and Last Note only if not already inside All Notes. Never post same text twice (ignore spaces/case/line breaks). Oldest first (undated first). Contacts+Pipelines notes → Leads item; Students notes → Student DB item, else subitem. Never cut text (split '(1/2)'). Note Date Modified never used.
- C17 STAGE MAP (19 rows, first match wins, then row 19 Aged Prospect if active stage and LAST ACTIVITY DATE > 60 days before migration day; write it in 'Aged Date'). Also Legacy Note line 'Pipeline (Ontraport): <Stage> / <Status>' per pipeline.
- C18 2 Contacts with Family Status 'Partner' (+ their pipelines/students) not loaded → EXCLUDED.
- C19 orphans → own Leads item, Stage Needs Review, NO_FAMILY_MATCH. Names: 'Family unknown – <First Last>' (student; blank → 'Family unknown – Student <ID>') / 'Family unknown – Pipeline <ID>'.
- C20 never-enrolled students (Lead/Lost/Gameplan/Trial or Assessment): subitem only; their Student DB values → SUBITEM Legacy Note '<Student Database column name>: <value>'; notes → Updates on subitem.
- C21 links to tutoringclub.pages.ontraport.net only in '(Legacy)' columns.
- C22 text > 2,000 chars → first 1,900 + ' … (full text in Updates)' + full text as Update '[<column> — full text]'.
- Numbers: Ontraport 0 = blank. Zip 4 digits → leading 0. Emails trim + lower-case.

## Load (tab 5) — order and links
L1 Leads items (group = Stage; all columns except LINK/MIRROR/FORMULA; crosswalk Contact ID → item) ·
L2 subitems (crosswalk Students ID → subitem) · L3 Student Database (group = Status) ·
L4 Family Database (group = Family Status) · L5 Test Scores, College Planning · L6 links · L7 Updates.
Links (write ONE side only; Monday fills the other):
K1 Family DB 'Leads Pipeline' ⇄ Leads 'Family Database' (write from Family DB) ·
K2 Student DB 'Family Database' ⇄ Family DB 'Students Database' (write from Student DB) ·
K3 Student DB 'Leads Pipeline' → Leads (one-way) ·
K4 Student DB 'Leads Student Row' ⇄ subitem 'Student Database' (may be blocked by Monday → ask Bilal; tab 9 not used) ·
K5 Test Scores 'Student' ⇄ Student DB 'Test Scores' · K6 College 'Student' ⇄ Student DB 'College Planning'
(K5/K6: never-enrolled → no link, NO_STUDENT_DB).
Limits (Pro): 10,000 calls/day, 2,500/min, 100 concurrent, 10M complexity/min. Batch ~25 mutations
per request (aliases). Retry on limit errors (wait retry_in_seconds); other errors → API_ERROR, continue.
Resume: check crosswalk before creating. Never hardcode IDs — read them after Step 4 (model.py).

## Outputs + checks (tab 8)
Files: crosswalk.csv · migration_log.csv · Historical_Consents.xlsx (1 row/family; 16 Students columns
marked 'CONSENTS FILE' in tab 6) · photo_review.xlsx (82 expected) · needs_review.xlsx · deceased_check.xlsx.
17 checks (Oct numbers): rows = LOADED + EXCLUDED; Leads = Contacts − 2 + orphans; subitems = Students
rows; Student DB 1,215 (Active 90 · Inactive 940 · Graduate 185); Family DB; Test 13 / College 46;
Aged Prospect ≈625; links 100%; mirrors; 0 new labels; phones +1 or logged; Photo 82; Updates equal;
IDs unique/no gaps/date order; TEST privacy; 20-record spot check per board; views.

## Steps (tab 2) — 13 steps
1 TEST workspace + token · 2 boards + plain columns · 3 LINK/MIRROR/FORMULA columns · 4 groups, hidden,
views, read all IDs into config (→ model.py) · 5 read exports as text, check tab-6 headers + unique IDs ·
6 build families · 7 staging tables + Legacy Notes + Updates · 8 Account/Student IDs + Historical
Consents · 9 load TEST · 10 checks, fix scripts, rebuild · 11 send Bilal · 12 LIVE · 13 hand over.
