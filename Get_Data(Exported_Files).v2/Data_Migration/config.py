"""Migration settings — one place for paths, API settings and run options.

Board / group / view / column IDs are NOT here: they live in each board's
model.py (filled after the boards are built — guide Step 4; never hardcode).
"""
import os
from datetime import date
from pathlib import Path

MIGRATION_DIR = Path(__file__).resolve().parent
# Migration criteria in use: the UPDATED version (Developer Migration Guide 12/09/26 rev 9, tab 10 CHANGE LOG).
# The older version stays in migrationCriteria/ for reference only (compare: tools/compare_criteria.py).
CRITERIA_DIR = MIGRATION_DIR / "Updated_MigrationCriteria"
GUIDE_DIR = CRITERIA_DIR / "TC_McLean_Developer_Migration_Guide"
FINAL_BOARDS_DIR = CRITERIA_DIR / "TC_McLean_Final_Monday_Boards"
FIELD_MAPPING_DIR = CRITERIA_DIR / "TC_McLean_Field_Mapping_Leads_Students_Families 2"
OPTION_LISTS_CSV = GUIDE_DIR / "11 OPTION LISTS.csv"     # tab 11: School (A1), old school names (A1b), State (A2)
FIELD_MAP_CSV = GUIDE_DIR / "6 FIELD MAP.csv"            # tab 6: every export column → where it goes
LEGACY_SKIP_CSV = GUIDE_DIR / "7 LEGACY & SKIP.csv"      # tab 7: Legacy Note lines + not migrated

# ── Input: our UPDATED data, cleaned through Data_Cleaning Step 3 (guide Step 5) ──
# This is the data we migrate. Row/column counts in the guide (October export) and in
# claude_Chat_Summary.md are references only — never targets for our data.
# Step 3 result per dataset (Contacts/Pipeline Stage 3 only flags duplicates, so their
# data is the Stage 2 merged-notes file; Students Stage 3 merges duplicates).
PROJECT_DIR = MIGRATION_DIR.parent
CLEANING_DIR = PROJECT_DIR / "Data_Cleaning"
INPUT_DIR = MIGRATION_DIR / "InputData"          # optional override: put files here and point INPUT_FILES at them
INPUT_FILES = {
    "Contacts": CLEANING_DIR / "Contacts" / "output" / "Stage_2" / "Merged_Notes.csv",
    "Pipelines": CLEANING_DIR / "Pipeline" / "output" / "Stage_2" / "Merged_Notes.csv",
    "Students": CLEANING_DIR / "Students" / "output" / "Stage_3" / "Final_Output.csv",
}
# MIGRATION_INPUT_STAGE=4 → read the Stage 4 'Cleaned_Data.csv' of each cleaning folder instead (user, 09 Dec 2026:
# test load from Stage 4). Same rows/columns as above today; Stage 4 only FLAGS placeholders.
if os.environ.get("MIGRATION_INPUT_STAGE") == "4":
    INPUT_FILES = {k: CLEANING_DIR / d / "output" / "Stage_4" / "Cleaned_Data.csv"
                   for k, d in (("Contacts", "Contacts"), ("Pipelines", "Pipeline"), ("Students", "Students"))}
# Record ID column per file (rule C7). 'Unique ID' is never used for matching.
RECORD_ID = {"Contacts": "Contact ID", "Pipelines": "ID", "Students": "ID"}

# Separator line between stacked notes (rule C16 / Data Facts row 'Notes are STACKED').
# The guide asks for the SAME separator in all 3 files (e.g. exactly 23 dashes).
# ⚠ Data_Cleaning Stage 2 currently writes different dividers per folder
#   (Contacts 20 dashes, Pipeline 23, Students 15) — align before the TEST load.
NOTE_SEPARATOR = {
    "Contacts": "-" * 20,
    "Pipelines": "-" * 23,
    "Students": "-" * 15,
}

# ── Column schema: what each column may hold (tools/build_schema.py → core/schema.py) ──
SCHEMA_DIR = PROJECT_DIR / ".claude" / "schema"

# ── Output (guide tab 8) ────────────────────────────────────────────────────
OUTPUT_DIR = MIGRATION_DIR / "output"
STAGING_DIR = OUTPUT_DIR / "staging"           # one staging table per board (Step 7)
CROSSWALK_CSV = OUTPUT_DIR / "crosswalk.csv"
MIGRATION_LOG_CSV = OUTPUT_DIR / "migration_log.csv"
HISTORICAL_CONSENTS_XLSX = OUTPUT_DIR / "Historical_Consents.xlsx"
PHOTO_REVIEW_XLSX = OUTPUT_DIR / "photo_review.xlsx"
NEEDS_REVIEW_XLSX = OUTPUT_DIR / "needs_review.xlsx"
DECEASED_CHECK_XLSX = OUTPUT_DIR / "deceased_check.xlsx"

# ── Monday API (guide tab 5) ────────────────────────────────────────────────
API_URL = "https://api.monday.com/v2"
API_VERSION = "2026-10"                  # same value on every call (tab 5)
API_TOKEN_ENV = "MONDAY_API_TOKEN"       # token in an environment variable (Step 1)
BATCH_SIZE = 25                          # mutations per request via GraphQL aliases (tab 5)
CREATE_LABELS_IF_MISSING = False         # NEVER True (START HERE rule 3)

# TEST first, LIVE only when Bilal says so (START HERE rules 5–6).
ENVIRONMENT = os.environ.get("MIGRATION_ENV", "TEST")      # "TEST" or "LIVE"
WORKSPACE_NAME = {"TEST": "TC McLean – TEST", "LIVE": None}  # LIVE name: ask Bilal
FILL_PEOPLE_COLUMNS = ENVIRONMENT == "LIVE"                  # People columns empty in TEST (C13)
DRY_RUN = os.environ.get("MIGRATION_DRY_RUN", "1") == "1"    # 1 = build staging only, no API writes

# Day the migration runs — used by the Stage map (C17 rows 9 and 19: 60-day Aged Prospect rule).
MIGRATION_DATE = date.fromisoformat(os.environ["MIGRATION_DATE"]) if os.environ.get("MIGRATION_DATE") \
    else date.today()

# Monday People columns (rule C13, rev 7): filled ONLY by the separate People pass (tab 5 L8) from
# people_map.csv (ontraport_name, monday_email); user IDs are looked up by email at run time — never hard-coded.
PEOPLE_MAP_CSV = MIGRATION_DIR / "people_map.csv"
PEOPLE_PLAN_CSV = OUTPUT_DIR / "people_plan.csv"
MONDAY_USERS = {}          # kept for older scripts; the People pass does not use it


ENV_FILE = PROJECT_DIR / ".env"      # private: holds MONDAY_API_TOKEN (never printed, never committed)


def load_env():
    """Load KEY=VALUE lines from the project .env into os.environ (existing env vars win).
    Values are never printed."""
    if not ENV_FILE.exists():
        return
    for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key, value = key.strip(), value.strip().strip('"').strip("'")
        if key and value and key not in os.environ:
            os.environ[key] = value


def api_token():
    load_env()
    token = os.environ.get(API_TOKEN_ENV)
    if not token:
        raise RuntimeError(f"No Monday API token: put {API_TOKEN_ENV}=<token> in {ENV_FILE.name} at the project root.")
    return token


def workspace_id():
    """Optional existing workspace (MONDAY_WORKSPACE_ID in .env); None → the setup script creates one."""
    load_env()
    value = os.environ.get("MONDAY_WORKSPACE_ID", "").strip()
    return int(value) if value.isdigit() else None
