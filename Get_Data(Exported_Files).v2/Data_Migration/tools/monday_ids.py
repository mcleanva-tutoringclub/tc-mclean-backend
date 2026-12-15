"""Monday IDs per ACCOUNT + WORKSPACE ("profile").

Board / group / view / column IDs are different in every Monday account. The project is tested
on a testing account first and later run on the client's account (new token + workspace in .env).
So IDs are kept per profile:

    Data_Migration/monday_ids/<profile>.json   snapshot of all IDs for one account + workspace
    Data_Migration/monday_ids/active.json      which profile the IDs in the model.py files belong to

profile = 'acct<account id>_ws<workspace id>' (account name is stored for humans).

ensure_profile() runs at the start of every Monday command:
  • same profile as model.py → nothing to do
  • different profile → save model.py IDs into the OLD profile's snapshot, then load the NEW profile's
    snapshot into model.py (or clear all IDs if this account has none yet → 'build' creates the boards).
assert_profile() is called by any script that WRITES data, so IDs of one account are never used on another.
"""
import json
from datetime import datetime
from pathlib import Path

from tools.build_models import BOARDS, MIGRATION_DIR, load_existing, update_ids

IDS_DIR = MIGRATION_DIR / "monday_ids"
ACTIVE_FILE = IDS_DIR / "active.json"
MODEL_FILES = [out for _f, out, _n, _k in BOARDS]


def current_account(api):
    data = api.query("query { me { account { id name } } }")
    acc = data["me"]["account"]
    return {"id": str(acc["id"]), "name": acc["name"]}


def profile_key(account_id, workspace_id):
    return f"acct{account_id}_ws{workspace_id}"


def read_active():
    return json.loads(ACTIVE_FILE.read_text(encoding="utf-8")) if ACTIVE_FILE.exists() else {}


def collect_ids():
    """{model file: {board_id, groups, views, columns}} from the model.py files."""
    out = {}
    for rel in MODEL_FILES:
        old = load_existing(MIGRATION_DIR / rel)
        board = old.get("BOARD", {})
        out[rel] = {
            "board_id": board.get("board_id"),
            "groups": {g: gid for g, gid in board.get("groups", {}).items() if gid},
            "views": {v["name"]: v.get("view_id") for v in board.get("views", []) if v.get("view_id")},
            "columns": {c["name"]: c.get("column_id") for c in old.get("COLUMNS", []) if c.get("column_id")},
        }
    return out


def has_ids(ids):
    return any(x["board_id"] or x["columns"] for x in ids.values())


def save_snapshot(profile, account, workspace_id):
    IDS_DIR.mkdir(parents=True, exist_ok=True)
    snap = {"profile": profile, "account": account, "workspace_id": workspace_id,
            "saved_at": datetime.now().isoformat(timespec="seconds"), "boards": collect_ids()}
    (IDS_DIR / f"{profile}.json").write_text(json.dumps(snap, indent=1, ensure_ascii=False), encoding="utf-8")
    ACTIVE_FILE.write_text(json.dumps({"profile": profile, "account": account, "workspace_id": workspace_id},
                                      indent=1, ensure_ascii=False), encoding="utf-8")
    return snap


def load_snapshot_into_models(profile):
    """Replace every ID in model.py with the profile's snapshot (or clear them if none)."""
    path = IDS_DIR / f"{profile}.json"
    boards = json.loads(path.read_text(encoding="utf-8"))["boards"] if path.exists() else {}
    for rel in MODEL_FILES:
        ids = boards.get(rel, {})
        update_ids(rel, board_id=ids.get("board_id"), groups=ids.get("groups"),
                   views=ids.get("views"), columns=ids.get("columns"), clear=True)
    return bool(boards)


def ensure_profile(api, workspace_id):
    """Make model.py hold the IDs of the CURRENT account + workspace. Returns (profile, account)."""
    account = current_account(api)
    profile = profile_key(account["id"], workspace_id)
    active = read_active()
    if active.get("profile") == profile:
        return profile, account
    if active.get("profile"):
        # model.py holds another profile's IDs → keep them in that profile's snapshot first
        save_snapshot(active["profile"], active.get("account", {}), active.get("workspace_id"))
        print(f"Saved IDs of previous profile {active['profile']} ({active.get('account', {}).get('name', '')}).")
    elif has_ids(collect_ids()):
        # IDs written before profiles existed were made with the current token → adopt them
        save_snapshot(profile, account, workspace_id)
        print(f"Existing model.py IDs adopted as profile {profile} (account '{account['name']}').")
        return profile, account
    found = load_snapshot_into_models(profile)
    ACTIVE_FILE.write_text(json.dumps({"profile": profile, "account": account, "workspace_id": workspace_id},
                                      indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"Active Monday profile: {profile} — account '{account['name']}', workspace {workspace_id} "
          + ("(IDs loaded from its snapshot)." if found else "(no IDs yet — 'build' will create the boards)."))
    return profile, account


def assert_profile(api, workspace_id):
    """Stop if model.py IDs belong to a different account/workspace than the current token/.env."""
    account = current_account(api)
    profile = profile_key(account["id"], workspace_id)
    active = read_active().get("profile")
    if active != profile:
        raise SystemExit(f"STOP: model.py IDs belong to profile {active!r}, but the token/workspace is {profile!r}. "
                         f"Run 'python Data_Migration/tools/monday_setup.py sync' (or build) first.")
    return profile


def list_profiles():
    active = read_active().get("profile")
    for p in sorted(IDS_DIR.glob("acct*.json")) + sorted(IDS_DIR.glob("unknown*.json")):
        s = json.loads(p.read_text(encoding="utf-8"))
        n = sum(1 for b in s["boards"].values() if b.get("board_id"))
        mark = "*" if s["profile"] == active else " "
        print(f"{mark} {s['profile']:<32} {s['account'].get('name', ''):<28} ws {s['workspace_id']}  "
              f"{n} boards  saved {s['saved_at']}")
