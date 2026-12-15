"""migration_log.csv and crosswalk.csv (guide tab 8) + resume support (tab 5 'Resume')."""
import csv
from datetime import datetime

import config

ISSUE_TYPES = {"EXCLUDED", "CONFLICT", "UNKNOWN_VALUE", "INVALID_FORMAT", "NO_FAMILY_MATCH",
               "NO_STUDENT_DB", "NOT_A_USER", "NOTES_NOT_SPLIT", "API_ERROR",
               "STAGE_FALLBACK"}                                      # tab 8 rev 9 (rule C23)
LOG_FIELDS = ["timestamp", "step", "file", "ontraport_id", "monday_item_id", "field", "value",
              "issue_type", "detail"]
CROSSWALK_FIELDS = ["file", "ontraport_id", "status", "monday_board", "monday_item_id",
                    "monday_parent_item_id", "account_id", "student_id", "loaded_at"]


def _append(path, fields, row):
    path.parent.mkdir(parents=True, exist_ok=True)
    new = not path.exists()
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        if new:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in fields})


def log(step, file, ontraport_id, issue_type, detail="", field="", value="", monday_item_id=""):
    """Write one issue to migration_log.csv (START HERE rule 7: log everything)."""
    if issue_type not in ISSUE_TYPES:
        raise ValueError(f"Unknown issue_type {issue_type!r}; allowed: {sorted(ISSUE_TYPES)}")
    _append(config.MIGRATION_LOG_CSV, LOG_FIELDS, {
        "timestamp": datetime.now().isoformat(timespec="seconds"), "step": step, "file": file,
        "ontraport_id": ontraport_id, "monday_item_id": monday_item_id, "field": field,
        "value": value, "issue_type": issue_type, "detail": detail})


def record(file, ontraport_id, status, monday_board="", monday_item_id="", monday_parent_item_id="",
           account_id="", student_id=""):
    """Write one crosswalk row right after an item is created (Step 9)."""
    _append(config.CROSSWALK_CSV, CROSSWALK_FIELDS, {
        "file": file, "ontraport_id": ontraport_id, "status": status, "monday_board": monday_board,
        "monday_item_id": monday_item_id, "monday_parent_item_id": monday_parent_item_id,
        "account_id": account_id, "student_id": student_id,
        "loaded_at": datetime.now().isoformat(timespec="seconds")})


def loaded(monday_board):
    """Resume: {(file, ontraport_id): monday_item_id} already created on this board."""
    path = config.CROSSWALK_CSV
    if not path.exists():
        return {}
    with open(path, newline="", encoding="utf-8") as f:
        return {(r["file"], r["ontraport_id"]): r["monday_item_id"]
                for r in csv.DictReader(f)
                if r["monday_board"] == monday_board and r["status"] == "LOADED" and r["monday_item_id"]}
