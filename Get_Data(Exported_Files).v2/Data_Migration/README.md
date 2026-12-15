# Data_Migration — Ontraport → Monday.com

Builds the Monday load for TC McLean from the 3 cleaned Ontraport exports, following the
**Developer Migration Guide** exactly (`migrationCriteria/TC_McLean_Developer_Migration_Guide/`).
Progress: `../.claude/TASKS.md`. Rules digest: `../.claude/memory/migration_rules_digest.md`.

## Layout
```
Data_Migration/
├── README.md                 This file
├── config.py                 Paths, record IDs, note separators, API + run settings
├── core/                     Shared code (all boards)
│   ├── rules.py              Common rules C2–C22 (tidy, phones, dates, Calendly, family number, labels…)
│   ├── readers.py            C1 read as text + Step 5 checks (headers, unique IDs)
│   ├── families.py           Step 6: families, latest pipeline, Partners, orphans (C7, C9, C18, C19)
│   ├── monday_values.py      column_values JSON per Monday type (tab 5)
│   ├── monday_api.py         GraphQL client: batching, retry, dry run, mutation builders
│   └── logbook.py            migration_log.csv + crosswalk.csv + resume
├── Leads_Pipeline/
│   ├── model.py              B1  — 145 columns, 15 groups, 10 views + ID slots
│   └── model_subitems.py     B1b — 20 subitem columns + ID slots
├── Student_Database/model.py B2  — 133 columns, 4 groups, 8 views
├── Family_Database/model.py  B3  — 53 columns, 5 groups, 5 views
├── Test_Scores/model.py      B4  — 177 columns, 1 group, 4 views
├── College_Planning/model.py B5  — 61 columns, 1 group, 4 views
├── tools/
│   ├── build_models.py       Regenerate all model.py from the guide (keeps filled IDs) + update_ids()
│   ├── monday_setup.py       check / plan / build --yes / sync: build boards in Monday, write IDs back
│   └── check_ids.py          Show which Monday IDs are still missing
├── InputData/                Optional override folder (by default the input is Data_Cleaning Step 3 output — config.INPUT_FILES)
├── output/                   staging/, crosswalk.csv, migration_log.csv, review files (tab 8)
├── migrationCriteria/        Client-approved criteria (guide = source of truth)
└── RelationShip.md · datatypes.md · monday_web_search.md · MondayStructure.md   reference notes
```

## Building the boards in Monday + IDs (guide Steps 1–4) — `tools/monday_setup.py`
1. Put your token in `.env` at the project root: `MONDAY_API_TOKEN=…` (optional `MONDAY_WORKSPACE_ID=…`).
   `.env` is private: it's git-ignored and Claude may not read it.
2. `python Data_Migration/tools/monday_setup.py check` tests the token (prints OK and your user name only).
3. `python Data_Migration/tools/monday_setup.py plan` shows everything `build` would create, with no changes.
   It also writes `output/label_plan.csv`: every Status/Dropdown label, including those added from the export (rule C12). Review it.
4. `python Data_Migration/tools/monday_setup.py build --yes` does the build:
   - Creates the workspace 'TC McLean – TEST' (its ID is saved in `monday_workspace.json`), the 5 boards with exact names, every plain column in guide order with its labels, the subitem columns, the LINK columns (tab 5 K1–K6, renaming the other side of two-way links), the MIRROR and FORMULA columns, and the groups.
   - Then it reads every ID back into each `model.py` automatically.
   - **Nothing is created or deleted without `--yes`.**
5. `python Data_Migration/tools/monday_setup.py sync` only reads the IDs from Monday into `model.py`, with no creation.
   It reports columns missing in Monday and extra columns not in the guide.

**Several Monday accounts (testing account now, client account later):** IDs are different in every account, so
they are stored per **profile** (account + workspace) in `monday_ids/<profile>.json`. The `model.py` files always hold
the active profile's IDs, and `monday_ids/active.json` records which profile that is.
- Every `plan`, `build` or `sync` detects the account and workspace from `.env`.
- **When you change the token or workspace,** the old account's IDs are saved to their snapshot, and the new account's snapshot is loaded (or IDs start empty, so `build --yes` creates the boards there).
- Switching back later reloads the saved IDs, and nothing is lost.
- `python Data_Migration/tools/monday_setup.py profiles` lists the saved profiles (`*` marks the active one).
- Scripts that write data refuse to run if `model.py` holds another account's IDs (`monday_ids.assert_profile`).

**If you delete a board or column in Monday:** run `build --yes` again. A missing board is created again and its old IDs are replaced; missing columns and groups are added.
Link columns on other boards that pointed to the deleted board are reported; add `--fix-links` to recreate them.

**Test load:** `python Data_Migration/tools/test_load.py` previews 1–2 families; add `--yes` to load them
(optionally `--families 1 --contact-id 3863`). It writes Leads + subitems + Student/Family DB items, links and
Updates, for a partial set of columns, and fills in the crosswalk.

**Not automated yet:** the saved views, hidden columns ('Legacy Info'), locked-column permissions and Main Table renames (B-tab 'VIEWS'). Do these in Monday, then run `sync` to store the view IDs.

## Filling in the Monday IDs by hand (optional — `sync` does it for you)
Open each `model.py` and fill:
- `BOARD["board_id"]`
- `BOARD["groups"]` → each group name's ID
- `BOARD["views"][i]["view_id"]`
- every `COLUMNS[i]["column_id"]`

Then run `python Data_Migration/tools/check_ids.py` to see what's still missing. Never invent IDs:
read them from Monday. Re-running `tools/build_models.py` after a guide update keeps every ID you filled.

## Running (when the staging builders and the loader exist)
- Token: set the environment variable `MONDAY_API_TOKEN`.
- `MIGRATION_DRY_RUN=1` (default) builds staging only, with no API writes.
- `MIGRATION_ENV=TEST` (default) targets the TEST workspace 'TC McLean – TEST'. People columns stay empty.
- `MIGRATION_DATE=YYYY-MM-DD` sets the migration day for the 60-day Aged Prospect rule (default today).
