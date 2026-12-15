# Open questions / missing inputs (ask the user / Bilal)

## Missing files
1. Guide tab 6 FIELD MAP: **covered by F6** (core/field_map.py; header check passes, 16 consents fields).
   If the real tab 6 arrives, compare it (exact header spellings, the 'CONSENTS FILE' row numbers).
2. Guide tab 7 LEGACY & SKIP: **covered by F1–F5 LEGACY NOTE / NOT MIGRATED** (legacy_note_spec.md).
   If the real tab 7 arrives, compare the line order and labels.
3. Tab 9 is NOT used (user decision). Ask Bilal directly for: Monday user list (C13), Harrison's school
   list, Google Drive list, K4 fallback, LIVE workspace name.
4. ✅ Handoff received 24 Nov → `migrationCriteria/Handoff_Monday_Build_and_Migration.md`.
Until tabs 6/7 arrive: Legacy Note builders and the header check cannot be finished exactly.

## Found during the TEST load (24 Nov)
- Stage map edge case: family 3376 (Van Cohen) has a Current Student, but its latest pipeline is
  'Trial hour / Pending' → C17 row 9 (active stage) → last activity 2025-09-21 > 60 days → **Aged Prospect**.
  Row 15 ('any student enrolled → Enrolled') only applies when no pipeline stage exists. This follows the guide
  exactly; ask Bilal whether an enrolled family in an aged sales stage is intended.

- C14 gap: 14 'Family unknown' orphan items (1 pipeline + 13 students) have NO Lead Created Date (B1 #16 steps 1–4
  all empty). The guide doesn't say where they go in the Account ID order → they're numbered LAST (lower ID first).
  Confirm with Bilal.

- C9 'latest pipeline' wording ("latest 'Date & Time Initiated' (if blank: latest 'Date Added')"): we read it as
  each pipeline being dated by its Initiated date, else its Date Added, with the most recent winning (reading A,
  core/families.py). The other reading (B: pipelines with an Initiated date always win) changes the Stage of 5
  families: 1134 & 1937 (A Enrolled / B Dead), 5637 & 678 (A Aged Prospect / B Enrolled), 1758 (A Results Meeting
  Scheduled / B Maybe Later). In all 5, the newer pipeline has only a Date Added. Recommended: A. Confirm with Bilal.

## Pending decisions (from claude_Chat_Summary.md §7 + our findings)
- Michelle: Test Scores / College Planning — only students with data (Proto design: 13 / 46) or every student?
- Duplicate removal + final column filtering on the new full exports (use tab 6 headers, not the client keep-list).
- Data cleaning files not yet approved by Michelle (must be done before LIVE).
- Monday users (Michelle, Michael; Success Coaches as guests). People columns empty in TEST.
- Monday admin access + API token + LIVE workspace name.
- K4 subitem link may be blocked by Monday → ask Bilal for the fallback.
- Michelle's sign-off on TEST boards before LIVE.
- Notes separator: align Data_Cleaning Stage 2 to ONE separator in all 3 files (guide).
- Placeholders, '+61' phones, test/spam/bot records, duplicate households, shifted dropdown rows: these are
  **CLEANING items** (handoff §9). They stay as-is in TEST, and the cleaning process handles them before LIVE (after
  Michelle approves the 4 cleaning files). Stage 4 stays flag-only.
- Graduation Year: handoff §2.4 says blank until confirmed with Michelle; guide B2 #9 says copy → ask Bilal.
- Legacy lines in the Final Boards but not in tab 7 (core/legacy_spec.PENDING_FINAL_BOARDS_ONLY): Contacts' own
  Pipeline Stage/Status line, Pipeline Tags line, Reason Student Left → confirm with Bilal.
- Legacy labels: tab 7 (from the handoff) names some lines in short form ('Date Modified', 'Pipeline Date Modified');
  we use the F-tab 'Written as' style ('… (Ontraport)'). Confirm against the real tab 7 if it's provided.
- Orphan manual matches (Open Question #1: 19 of 25 pipelines traced; F1b: 5 students via the MCL):
  the guide sends all orphans to Needs Review → ask whether to apply those matches before migration.
- Application 1–10 (Admission Type source) is not among F6's 744 approved fields and was 0 filled → needed in the re-export.
- Students Stage 3 in Data_Cleaning MERGES duplicates by name/DOB/email/SMS; guide Step 5 only
  requires unique record IDs — confirm that this merge is the approved duplicate removal.

## Found during the ~100-record sample load (25 Nov)
- B1 #1 item name has NO fallback when Contacts 'Name', 'First Name', 'Last Name' are blank AND the family has no
  students: 116 Contacts rows in our data (43 of them have pipelines). Monday refuses an empty item name → item not
  created, API_ERROR logged (4 in the sample: 6141, 6142, 6159, 6162). Ask Bilal for the name rule (or treat as
  cleaning: empty/test contacts).
- Weblead Grade Level(s)/School(s) (B1 #95/#96, 'Copy'): a few pipelines hold raw web-form HTML in these fields
  (export problem). Copied as-is; Monday strips part of the HTML, so the read-back differs for 3 items. Cleaning item.

## 09 Dec 2026 (guide rev 9) — for Bilal
- STEP 5 STOP: rev 9 tab 6 lists Students 'Application 1'–'Application 10' as COLUMN (College Planning). Our cleaned
  Students export does not have them (Stage 1 keep-list) → re-export / cleaning fix needed before any data load.
  `tools/migrate.py` refuses to load until they are present.
- Tab 9 'FROM BILAL' now exists as a file. The user's 24 Nov decision was "tab 9 not used" → confirm with the user.
- Data load on the client account ('Temp Ontraport Migration Boards'): only after Bilal says so (TEST first, --sample).
- UNKNOWN_VALUE at staging (rev 9 labels): Packages Recommended 43 · School 30 · Grade Level 28 · School District 23 ·
  Planned Packages 23 → staging_check/staging_issues.csv (Legacy Note + log, as C12).
- Nameless empty contacts (6142 placeholder email '<Contact's+E-mail>', 6159, 6162, 6163, 6164 …): no Name, no First/
  Last Name, no student → B1 #1 gives no item name and Monday refuses an empty name (API_ERROR). Not guessed. Ask Bilal:
  remove in cleaning (placeholder/empty records) or give a name rule.
- Weblead School(s) / Grade Level(s): some pipelines hold raw HTML from the web form; copied as the rule says, Monday
  strips tags → 6 read-back diffs. Ask whether these 2 columns should also remove HTML like Weblead Student Notes.
- 10 Dec: nameless empty contacts now load with item name 'Contact <Contact ID>' (logged INVALID_FORMAT) because the
  test-case list requires a fallback name and C25 says never skip an item — confirm the wording with Bilal.
- 10 Dec: TEST cases 15/16 (special row 900124) need TC_McLean_TEST_Records_for_Developer.xlsx — not on this machine.
- 10 Dec: SHIFTED COLUMNS — 27 Students (IDs 2048–2089, one import batch) have School/Grade/District shifted:
  'Grade Level' holds the school, 'School Name' holds the district, 'School District' holds the marketing source
  (53 cells; + Pipelines 703 'Web Inquiry - School' = '10'). Loaded per C12 (blank + Legacy Note + UNKNOWN_VALUE
  'COLUMN_MISMATCH'). NOT auto-repaired (rule 8, no guessing). Ask Bilal: may the script move them back
  (School ← Grade Level value, District ← School Name value, Source ← School District value; Grade unknown)?
  List: Data_Migration/output/schema_check/flagged_cells.csv.
