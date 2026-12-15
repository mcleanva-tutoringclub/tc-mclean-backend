# TASKS — progress tracker (update after every work session)

Legend: [x] done · [ ] to do · [~] started · [!] blocked (reason)
Guide step numbers refer to `TC_McLean_Developer_Migration_Guide/2 STEPS.csv`.

## A. Data cleaning (Data_Cleaning/) — separate process
- [x] A1 Stage 1 column filter per dataset (client keep-lists) + required-column check (Dimensions)
- [x] A2 Stage 2 merge note-split rows (record IDs unique afterwards)
- [x] A3 Stage 3 duplicates by conditions (Contacts/Pipeline flag only; Students merges)
- [x] A4 Stage 4 placeholders — FLAG ONLY (`REMOVE_PLACEHOLDERS = False`)
- [x] A5 Auto-move new exports from `Imported_Ontraport_Files/` (copy → verify → delete)
- [x] A6 Stage 1 keep-lists = F6's 744 approved fields (verified identical). Application 1–10 isn't approved in F6
      → needs adding to the re-export (F0 build note)
- [ ] A7 Use ONE note separator in all 3 files (guide: e.g. 23 dashes) — today 20 / 23 / 15
- [ ] A8 Placeholder removal is a CLEANING item (handoff §9): keep flag-only for TEST; apply in the cleaning process
      before LIVE. Confirm Students Stage 3 merge = the approved duplicate removal.
- [ ] A9 Michelle approves the cleaning files (before LIVE)

## B. Migration setup (Data_Migration/)
- [x] B1 Read all guide tabs present (1–5, 8, B1–B5) + chat summary; digest in `.claude/memory/`
- [x] B2 Folder per board + `model.py` generated from B tabs (all columns, labels, rules, views, ID slots)
      — `tools/build_models.py` (keeps filled IDs), `tools/check_ids.py`
- [x] B3 `config.py` (paths, record IDs, separators, API, TEST/LIVE, DRY_RUN, MIGRATION_DATE)
- [x] B4 `core/rules.py` C2–C22 helpers — tested on guide examples
- [x] B5 `core/readers.py` C1 + Step 5 checks (headers, unique IDs)
- [x] B6 `core/families.py` C7/C9/C18/C19 — verified: 2 Partners, 25 + 22 orphans, 52 multi-pipeline families
- [x] B7 `core/monday_values.py` (tab 5 formats), `core/monday_api.py` (batch, retry, builders), `core/logbook.py`
- [x] B8 Read Final Boards F0–F6 + Field Mapping (Read Me, New Fields, Open Questions; tabs 1–3 via F tabs)
      → `.claude/memory/criteria_cross_reference.md`
- [x] B9 Tab 6 substitute: `core/field_map.py` reads F6 (744 approved fields) — Step 5 header check PASSES on our
      Step 3 data; 16 Historical Consents fields found
- [x] B10 Tab 7 substitute: `Data_Migration/legacy_note_spec.md` (Legacy Note lines + Not migrated, from F1–F5)
- [x] B11 Migration input = our data cleaned through Data_Cleaning Step 3 (config.INPUT_FILES); tab 9 not used
- [ ] B12 Optional: the real guide tabs 6/7 + `Handoff_Monday_Build_and_Migration.md` if the user has them

## C. Staging builders (Step 7) — one per board, every column per its B-tab rule
- [ ] C1 Leads Pipeline (B1, 145 cols): Stage map C17, Lead Created/Inquiry/Aged dates, merges, Legacy Note (needs tab 7)
- [ ] C2 Subitems (B1b, 20 cols) incl. C20 never-enrolled Legacy Note
- [ ] C3 Student Database (B2, 133 cols): Status/groups, health merges, Photo Permission, enrollment periods
- [ ] C4 Family Database (B3, 53 cols): Family Status Active/Inactive, Director, review fields
- [ ] C5 Test Scores (B4, 177 cols): who gets an item, latest/best (actual attempts, composite > 0)
- [ ] C6 College Planning (B5, 61 cols): who gets an item
- [ ] C7 Updates builder (C16 + notes table + C22 full-text updates)
- [x] C8a Legacy spec: `core/legacy_spec.py` (Legacy Note lines + hidden Legacy columns, by source file Contacts /
      Pipelines / Students; from F1–F5, F6, mapping sheets, guide rules) — verified against data, F6, models
- [x] C8b Legacy spec aligned to the guide's tab 7 (from the handoff): Leads 18 lines, subitem 3, Student DB 12, in
      order; 3 Final-Boards-only lines kept as PENDING — re-verified (66 fields present, F6 Legacy fully covered)
- [ ] C8 Legacy Note builder per board (C15) using `core/legacy_spec.py`
- [ ] C9 Labels pre-check: every value maps to a label or is logged (C12); list labels to create before load
- [ ] C10 Account IDs + Student IDs (C14); Historical_Consents.xlsx (16 fields from core/field_map.consents_fields());
      photo/needs_review/deceased files

- [x] C11 C17 STAGE MAP verified (24 Nov): `core/stage_map.py` is the single implementation (rows 1–19, verbatim
      comments, a trace of the deciding row, C9 value-level Stage/Status). Every Stage/Status/Sales Stage/Family Status/
      Student Status value in our data is covered by C17. 47 pipelines have a Status but no Stage → handled by rows 3/5
      via C9; the outcome is the same as before for all 2,472 families. `tools/stage_report.py` → output/stage_report.csv
      (all 2,519 items: Enrolled 816 · Aged Prospect 778 · Dead 777 · Needs Review 47 · Event Visitor 45 · Lead 22 ·
      Maybe Later 10 · RM Completed 8 · Eval Scheduled 7 · RM Scheduled 6 · Inquiry Completed 2 · Eval Completed 1).
      Open: C9 'latest pipeline' wording affects 5 families (open_questions.md).

## D. Monday build + load (needs boards + API token)
- [x] D0 `.env` (MONDAY_API_TOKEN, optional MONDAY_WORKSPACE_ID) + `.env.example` + `.gitignore`;
      `.claude/settings.json` denies Claude access to `.env`; `config.load_env()` / `api_token()`
- [x] D1 Script: `tools/monday_setup.py` — check / plan / build --yes / sync. Creates the workspace, boards,
      plain columns (status/dropdown labels from `core/labels.py`, C12), subitems, links K1–K6 (two-way
      reflection renamed), mirrors, formulas ({name}→{column_id}), groups; writes every ID into model.py;
      recreates deleted boards with --yes. Tested offline (plan, GraphQL text, ID write-back).
- [x] D1b Token in `.env` works (`check`: user Abdullah Amjid, the user's own TESTING account). Build started 24 Nov in
      'Main workspace' (3617682, user's choice) — boards created private.
- [x] D1c IDs per account/workspace profile (`tools/monday_ids.py`, `monday_ids/`, `profiles` command): the testing
      account now; the client account later (new token + workspace) without losing or mixing IDs
- [x] D1d BUILD DONE on the testing account (24 Nov, profile acct37855524_ws3617682, 'Main workspace', all boards
      private): Leads 5032645047 (144 cols, 15 groups) · Subitems 5032645073 (20) · Student DB 5032645075 (132, 4 groups)
      · Family DB 5032645092 (53, 5 groups) · Test Scores 5032645098 (177) · College 5032645125 (61). 11 link columns
      (6 + 5 reflections), 84 mirrors, 6 formulas. **K4 link to the subitems board WORKS** (no tab 9 #6 fallback
      needed). The API can't create 'subtasks' columns → script uses a temporary item + subitem (deleted after).
- [x] D1e TEST LOAD of 2 families (`tools/test_load.py --yes`): 3376 Van Cohen (Aged Prospect) and 3378 Kelly Miller
      (Enrolled): Leads items in Stage groups, subitems, Student DB + Family DB items, links K1–K4 (reflections fill
      automatically), mirrors show values, Updates posted with the C16 header. Partial columns only (listed by the
      script); Account IDs provisional 'A-TEST01/02'. Items stay on the testing account until reset.
- [x] D1f CORRECTED (user 24 Nov: "everything exactly as the developer guide"): test items with 'A-TEST01/02' deleted
      and reloaded. Now `core/ids.py` = C14 over ALL records (B1 #16 Lead Created Date, B1 #17 Inquiry Date):
      2,519 Leads items A-000001…A-002519 (Van Cohen 3376 = A-001408, Kelly Miller 3378 = A-001410), 1,228 Student
      IDs (Benjamin 2030 = S-001051, Sydney 2033 = S-000808). `core/legacy_builder.py` = tab 7 lines with their
      conditions (B1 #22 Dead Date, B1 #97 Best Time, C13 users). test_load also fixed: B1 #1 'Parent of' fallback,
      C8 copy-fill for City/Zip, C16 notes table rows 2–8, crosswalk = one row per export row (tab 8) + item_map.csv,
      `--reset`. Verified by reading items back from Monday.
      → RULE FOR ALL FUTURE WORK: every value/ID/label/format exactly per the guide row; never placeholders.
- [x] D1g FULL BUILDERS (25 Nov): `core/transform.py` = every written column of B1, B1b, B2, B3, B4, B5 per its guide
      row (`# B1 #n` comments), C12 via the boards' LIVE labels, C20 subitem lines, C22, C8/C9 conflicts logged. Ran over
      ALL records offline: no errors, all column names match the models. Never-filled columns are empty in the export
      itself (Birthday, Wedding Anniversary, Depression, Reason Left 7, most Pr. test columns, Application 1–10).
      `tools/migrate.py` = loader L1→L7 (resume via item_map, rejection → Legacy Note + INVALID_FORMAT, links one side,
      Updates batched) + `--sample` stratified TEST sample (95 Contacts · 101 Pipelines · 138 Students: all 12 Stage
      groups present in our data, 17 C17 rows + row 19, all 7 Student Statuses, orphans, TS/CP, edge cases) →
      output/sample_coverage.csv. `tools/verify_load.py` = read-back check per column → output/verify_report.csv.
      Decisions to confirm with Bilal: C12 lines of Family DB → Leads Legacy Note, of Test Scores / College → student's
      Legacy Note (those boards have no Legacy Note column); orphan students' SD item gets K4 only (K2/K3 match on family).
- [x] D1h SAMPLE LOADED (25 Nov, testing account): 99 of 103 Leads items, 138 subitems, 61 Student DB, 40 Family DB,
      6 Test Scores, 8 College Planning, 108 link writes, 203 Updates. verify_load: 23,141 column checks OK; only diffs =
      4 nameless contacts (not created) + 3 Weblead fields with raw HTML (see open_questions.md).
- [x] D2a VIEWS DONE (30 Nov, testing account): `tools/monday_views.py --yes` created all 31 saved Table views from
      B1–B5 (Leads 10, Student DB 8, Family DB 5, Test Scores 4, College 4; subitems none). Each view shows only the
      item name (+ subitems on Leads) + the columns whose column 10 names it; Leads subitem columns per B1b column 10;
      filters/sorts per the VIEWS text. Read back: 31/31 match (hidden columns, subitem columns, filters, sorts, IDs).
      View IDs in model.py; `tools/views_doc.py` → Data_Migration/views.md (doc per board/view).
- [ ] D2 Still by hand (API can't): rename each Main Table to its DEFAULT view name, hide the Hidden columns on the Main Table,
      Main Table renames, locked-column permissions (B2) → script or by hand, then `sync`
- [ ] D2b Verify on the first real build: dropdown single choice (limit_select / label_limit_count 1),
      reflection column created for two-way links, subitems board id from the 'Subitems' column settings,
      K4 link to the subitems board allowed, mirror `defaults` accepted, formula syntax accepted
- [x] D2c GUIDE REV 9 (09 Dec 2026): criteria now in `Data_Migration/Updated_MigrationCriteria/` (guide rev 9 with tabs
      6, 7, 9, 10, 11). Old vs new compared by `tools/compare_criteria.py` → output/criteria_update/. Models regenerated
      (Leads 145 · Subitems 20 · Student DB 133 · Family DB 52 · Test Scores 156 · College 61); scripts updated (see
      output/00_RUN_SUMMARY_2026-12-09_rev9.md §5). Old models/outputs → legacy/before_guide_rev9_2026-12-09/.
- [x] D2d BUILD ON THE CLIENT ACCOUNT (09 Dec): account 17396567, workspace 'Temp Ontraport Migration Boards' 17802901,
      profile acct17396567_ws17802901. Boards private: Leads 18443446995 · Subitems 18443447009 · Student DB 18443447047 ·
      Family DB 18443447115 · Test Scores 18443447126 · College 18443447143. tests/test_board_columns.py 48 OK (exact
      count + order). 34 views (10/9/6/4/5). The testing account's IDs stay in snapshot acct37855524_ws3617682.
      NO DATA LOADED on the client account.
- [x] D2e Offline staging of all records `tools/stage_all.py` → output/staging_check/: 0 errors; Test Scores 13 and College
      46 = guide; C23 stages ≈ October (fallbacks 22 + 2 = guide); C24 1 Notes line = guide; check 20: 0.
- [!] D2f Step 5 STOP: Students export lacks 'Application 1'–'Application 10' (tab 6 COLUMN). Cleaning item (Stage 1
      keep-list) → re-export; migrate.py refuses to load until present. Tell Bilal.
- [x] D2h TEST LOAD 10 families from Data_Cleaning Stage 4 (09 Dec, client TEST boards): `MIGRATION_INPUT_STAGE=4
      migrate.py --first 10 --allow-missing-headers --yes` → 10 Leads · 11 subitems · 5 Student DB · 3 Family DB,
      13 links, 8 Updates, 0 API errors. `verify_load.py --first 10`: 1,989 column checks (532 with a value), 0 DIFF,
      links K1–K4 OK (K4 from the subitem side works). Fix found: Legacy Lead # / Prospect # / Student # loaded '0'
      (Ontraport empty number fields, tab 3) → `transform.legacy_num()` treats 0 as blank (CONFLICT 246 → 73).
      Data notes for Michelle: Contacts 37 'Preferred Name / Phonetic' holds a phone number (copied as-is).
      Items stay on the boards until `migrate.py --reset --yes`.
- [x] D2i RULE-COVERAGE SAMPLE LOADED (09 Dec, client TEST boards, Stage 4 data): `migrate.py --sample` now also picks
      the rev 9 rules (C23 rows, C24 note, C9 older-pipeline lines, Package Agreed, YTS→Financed, school/district/state
      maps, C25, …). Loaded 115 Leads · 160 subitems · 80 Student DB · 50 Family DB · 6 Test Scores · 7 College,
      204 links, 243 Updates. verify_load --sample: 25,631 checks, 6 DIFF (raw HTML in Weblead School/Grade — known),
      5 MISSING = empty contacts 6142/6159/6162/6163/6164 (no name at all → Monday refuses; for Bilal).
      MIGRATED_ITEMS.md (project root) = every item + test-case index (`tools/migrated_items_report.py`);
      output/id_register.csv/.md = all C14 IDs A-000001…A-002519, S-000001…S-001228 (`tools/id_register.py`;
      no stored counter — numbered by date each run, user 09 Dec). Items deleted later with `migrate.py --reset --yes`.
- [x] D2j DATA-MISMATCH TEST CASES (10 Dec, Bilal's 16-case list): `tools/test_cases.py --yes` loads the 14 real
      records ONE BY ONE (`migrate.py --records`) and matches each against Monday (`verify_load.py --records`):
      0 differences; 67 PASS · 0 FAIL (cases 15/16 = row 900124 only in TC_McLean_TEST_Records_for_Developer.xlsx →
      rules checked offline; workbook not on this machine). Fixes: phone with no digits ('na') → Legacy Note +
      INVALID_FORMAT; email C25 pre-check on the ORIGINAL value; impossible dates → Legacy Note + INVALID_FORMAT;
      nameless contact → item name 'Contact <ID>' (logged, ask Bilal); Monday drops '<word…>' text → U+200B after
      '<' in every Text/Long Text/Update (core/monday_values.keep_angle_text). Every run now appends to
      MIGRATED_ITEMS_LOGS.md (core/runlog.py). Targeted reset: `migrate.py --reset --records …`.
- [ ] D2g People pass (C13): people_map.csv → people_plan.csv (only Michelle is a user)
- [ ] D3 Step 9 loader: L1 → L7 with crosswalk + resume (rev 9 changes in; sample load on the client TEST boards only
      when Bilal says so)
- [ ] D4 Step 10 checks script (tab 8, 17 checks)
- [ ] D5 Steps 11–13 report to Bilal, LIVE, hand over (README)

## Session log
- 2026-11-24: cleaning stages 1–4 + dimensions + imports; migration environment set up (B1–B7);
  found missing tabs 6/7/9 and handoff file; recorded open questions.
- 2026-11-24 (later): read Final Boards + Field Mapping; tab 6/7 substitutes built (B9, B10);
  input switched to Step 3 data; tab 9 dropped (user).
- 2026-12-09: guide rev 9 compared + all scripts updated; boards rebuilt on the CLIENT account (exact columns,
  groups, 34 views); offline staging OK; blocked on Application 1–10 (Step 5).
- [x] D2k COLUMN SCHEMA + DATA-MISMATCH FILTER (10 Dec, user): `.claude/schema/` = one JSON per kind of value
  (school, grade_level, school_district, state, marketing_source, student/family status, pipeline stage/status, staff,
  packages) built by `tools/build_schema.py` from the guide lists; `core/schema.py` checks a cell;
  `tools/schema_check.py` → `output/schema_check/` (flagged cells + Monday items to fix later); loader's UNKNOWN_VALUE
  detail now says 'COLUMN_MISMATCH: value belongs to …'; `tools/pipeline.py` runs schema → check → (load → verify) →
  MIGRATED_ITEMS.md (now with errors + what to do per item, Part C = mismatches).
- [x] D2l STRUCTURE VERIFICATION (11 Dec, user): `Data_Migration/tests/structure_verification.py` → `STRUCTURE_VERIFICATION.md`
  (+ output/structure_check/columns.csv); step 0 of tools/pipeline.py (--strict before a load). Reads the guide CSVs fresh;
  checks board names, column count/names/order (LIS = which column was moved), types, labels (exact, order, one/several
  choices, label_plan extras), links K1–K6 (target, two-way partner, K3 one-way), mirrors (through/show), formulas,
  descriptions, groups, views. Mutation-tested (7 planted errors all caught). Result 11 Dec: all 567 columns match;
  only finding = empty default group 'Group Title' on the 5 main boards.
- [ ] Delete the empty default 'Group Title' group on the 5 boards (TEST, client account) — waiting for the user's OK.
- [ ] By eye in Monday (API can't read): view filters/sorts/shown columns, hidden legacy columns, locked mirrors.
- [ ] Ask Bilal: repair the shifted batch Students 2048–2089 (27 records, 53 cells) — see open_questions.md.
