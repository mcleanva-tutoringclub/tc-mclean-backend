# TC McLean — Ontraport → Monday.com (project memory for Claude)

Read this first in every new chat. Then read `.claude/TASKS.md` (progress) and the
memory files below before changing anything.

## What this project is
Move the client's data (TC McLean / Tutoring Club of McLean) from **3 Ontraport exports**
(Contacts, Pipelines, Students) into **5 Monday.com boards** using scripts + the Monday API.
Team lead / contact: **Bilal Raza** (Proto). Client contact: **Michelle** (Scott).

Two separate processes, two folders — never mix their code:
- `Data_Cleaning/` — prepares the exports (column filter → merge notes → duplicates → placeholders).
  One independent folder per dataset (Contacts / Pipeline / Students). See `ProjectStructure.md`.
- `Data_Migration/` — builds the Monday load from the cleaned exports, following the
  client-approved **Developer Migration Guide**. Board folders: `Leads_Pipeline/` (+ subitems),
  `Student_Database/`, `Family_Database/`, `Test_Scores/`, `College_Planning/`.

## Sources of truth (in this order — never guess)
1. `Data_Migration/Updated_MigrationCriteria/TC_McLean_Developer_Migration_Guide/` — **FINAL** rules (rev 9, 12/09/26;
   `config.GUIDE_DIR`). Tabs: 1 START HERE · 2 STEPS · 3 DATA FACTS · 4 COMMON RULES (C1–C25, Stage map C17, Student
   Stage map C23, Notes table) · 5 LOAD · 6 FIELD MAP (`core/field_map.py`) · 7 LEGACY & SKIP (`core/legacy_spec.py`,
   `core/legacy_builder.py`) · 8 OUTPUT & CHECKS (checks 1–21) · 9 FROM BILAL · 10 CHANGE LOG · 11 OPTION LISTS
   (School / State lists, `core/option_lists.py`) · B1/B1b/B2/B3/B4/B5 (one row = one Monday column).
   The old criteria (`migrationCriteria/`) are history only; differences in `Data_Migration/output/criteria_update/`
   (`tools/compare_criteria.py`). Final Boards / Field Mapping: also the updated copies in `Updated_MigrationCriteria/`.
   **Tab 9 is NOT used** (user decision, 24 Nov — tab 9 now exists as a file in rev 9; confirm with the user before using it). Things the guide sends to tab 9 (user list, school list, K4 fallback,
   LIVE name) → ask Bilal.

## The data we migrate (user decision, 24 Nov 2026)
Our UPDATED exports, cleaned through **Data_Cleaning Step 3** (config.INPUT_FILES):
Contacts + Pipeline `output/Stage_2/Merged_Notes.csv`, Students `output/Stage_3/Final_Output.csv`.
Counts in the guide (October: 2,434 / 1,518 / 2,377 …) and in claude_Chat_Summary.md are REFERENCE
only — never targets, never a reason to change our data. Our data: Contacts 2,474 · Pipelines 1,550 ·
Students 2,404 rows (IDs unique).
2. If something is unclear: `TC_McLean_Final_Monday_Boards/` (F0–F6, client-final board design, "Visible in", F6 coverage index).
3. Then `TC_McLean_Field_Mapping_Leads_Students_Families/` (client decisions + comments; "DOTHISFIRST!7. Open Questions").
4. `migrationCriteria/Handoff_Monday_Build_and_Migration.md` — Bilal's handoff (18 Nov): working style, decision log,
   the guide's **tab 7** quoted, K4 fallback, cleaning vs migration split. Then `migrationCriteria/claude_Chat_Summary.md`
   (18–24 Nov changes, views, open items).
   **Cleaning items stay out of the migration** (handoff §9): placeholders, '+61' phones, test/spam records etc. stay
   as-is in TEST.
A column rule in B1–B5 wins over a common rule C1–C22 (tab 4 row 2).

## 🔒 Secrets — `.env` is OFF-LIMITS to Claude
- The Monday API token lives in `.env` at the project root (`MONDAY_API_TOKEN=…`, optional `MONDAY_WORKSPACE_ID=…`).
- **Claude must NEVER read, open, print, grep, cat, copy or edit `.env`**, and never echo or log the token.
  `.claude/settings.json` denies it; respect that even if a tool would allow it. Only the user edits `.env`.
- Scripts load it at runtime through `Data_Migration/config.py` (`load_env()` / `api_token()`). The token value
  is never printed. `.env` is in `.gitignore`; `.env.example` shows the format.
- To check the token works, run `python Data_Migration/tools/monday_setup.py check` (prints only OK/ERROR + user name).

## Rules that must never be broken (guide tab 1)
1. Nothing is lost — every non-blank value → a column, Legacy Note, Update, or Historical Consents file
   (only tab 7 "Not migrated" columns are skipped).
2. Exact names — boards, columns, labels exactly as written, same order. Never add/rename.
3. No new labels — `create_labels_if_missing = false`. Value not a label → rule C12 (blank + Legacy Note + log UNKNOWN_VALUE).
4. Scripts only — never edit data by hand; the whole run must be repeatable on a new export.
5. TEST first (workspace 'TC McLean – TEST'); LIVE only when Bilal says so.
6. TEST is private — no guests/share links/integrations/automations; People columns EMPTY in TEST.
7. Log everything (migration_log.csv issue types: EXCLUDED, CONFLICT, UNKNOWN_VALUE, INVALID_FORMAT,
   NO_FAMILY_MATCH, NO_STUDENT_DB, NOT_A_USER, NOTES_NOT_SPLIT, API_ERROR).
8. When unsure: do not guess — log it, skip that one value, continue, tell Bilal.
Monday automations / internal Monday logic are NOT part of this job (and boards don't exist yet).

## Where things are in Data_Migration/
- `<Board>/model.py` — GENERATED from the guide B tab: every column (exact name, type, monday_type, HOW,
  labels, settings, source, rule, views) + empty **board_id / group ids / view ids / column_id** slots.
  The user fills the IDs after the boards are built (Step 4). Regenerate with
  `python Data_Migration/tools/build_models.py` (keeps filled IDs). Never hand-edit rules in model.py.
- `Leads_Pipeline/model_subitems.py` — B1b subitem columns.
- `config.py` — input paths, record IDs, note separators, API settings (version 2026-10, token env
  `MONDAY_API_TOKEN`, batch 25), TEST/LIVE, DRY_RUN, MIGRATION_DATE, Monday users map.
- `core/` — shared code: `rules.py` (C2–C22 helpers), `readers.py` (C1 + Step 5 checks),
  `families.py` (C7/C9/C18/C19), `field_map.py` (F6 approved fields / treatments / consents), `monday_values.py` (tab 5 formats), `monday_api.py` (client, batching,
  retry, mutation builders), `logbook.py` (migration_log + crosswalk + resume).
- `tools/check_ids.py` — lists IDs still missing in the models.
- `tools/monday_setup.py` — `check` / `plan` / `build --yes` / `sync`: builds the boards in Monday from the models and
  writes every board / group / view / column ID back into model.py (recreates deleted boards only with --yes).
  `core/labels.py` plans status/dropdown labels (C12; review `output/label_plan.csv`).
- `monday_workspace.json` — workspace ID per environment (not secret).
- `tools/monday_ids.py` + `monday_ids/` — **IDs per account + workspace profile.** The user tests on THEIR OWN testing
  account (Abdullah Amjid; workspace 'Main workspace' 3617682, profile acct37855524_ws3617682). Since 09 Dec `.env`
  points at the CLIENT account (17396567, workspace 'Temp Ontraport Migration Boards' 17802901, profile
  acct17396567_ws17802901): boards built there (structure only, no data). model.py holds the active profile's IDs; switching saves and restores per-profile
  snapshots automatically. Never reuse one account's IDs on another; loaders must call `assert_profile()`.
- `InputData/` — the 3 final exports to migrate (`Contacts.csv`, `Pipelines.csv`, `Students.csv`).
- `output/` — staging tables, crosswalk, log, review files (tab 8).
- Reference docs: `RelationShip.md` (how the 3 datasets link), `datatypes.md` (column types),
  `monday_web_search.md` (Monday API reference), `MondayStructure.md` (board overview).

## How to work here
- Read the guide row before writing code for a column; quote its rule in a comment (`# B1 #16`).
- Test rules on the real data (cleaned outputs in `Data_Cleaning/*/output/Stage_4/Cleaned_Data.csv`) and
  compare with the guide's expected numbers (tab 8, tab 3).
- Keep `.claude/TASKS.md` up to date: tick what is done, add what is found.
- Record new facts / decisions in `.claude/memory/` (update, don't duplicate).
- The user writes quickly by voice; "Anthroport/Anthropic" means **Ontraport**, "context" = **Contacts**.

## Memory files
- `.claude/memory/user_preferences.md` — how the user wants work done.
- `.claude/memory/migration_rules_digest.md` — the guide condensed (boards, rules, load order, links, checks).
- `.claude/memory/data_facts_and_findings.md` — what we verified in the real data + numbers.
- `.claude/memory/criteria_cross_reference.md` — Final Boards F0–F6 + Field Mapping + Open Questions vs the guide.
- `.claude/memory/open_questions.md` — missing inputs, conflicts, decisions pending.
- `.claude/TASKS.md` — task tracker / progress.
