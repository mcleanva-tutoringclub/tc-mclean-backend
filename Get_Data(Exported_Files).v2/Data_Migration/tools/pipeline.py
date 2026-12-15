"""PIPELINE — the whole migration run in one command, in this order:

    0. tests/structure_verification.py → STRUCTURE_VERIFICATION.md (boards vs guide: column order, types, labels,
                                                       links, mirrors, formulas, descriptions, groups, views)
    1. build_schema.py      → .claude/schema/*.json   (what each column may hold, from the guide + board labels)
    2. schema_check.py      → output/schema_check/    (every cell that holds another column's value = items to target)
    3. migrate.py           → Monday                  (only with --load; the loader applies C12 to flagged values:
                                                       blank + Legacy Note + UNKNOWN_VALUE 'COLUMN_MISMATCH: …')
    4. verify_load.py       → output/verify_report.csv (only with --load: read back + compare with the rules)
    5. migrated_items_report.py → MIGRATED_ITEMS.md   (new vs previous items, status, errors, what to do)

    MIGRATION_INPUT_STAGE=4 python Data_Migration/tools/pipeline.py                       # steps 1, 2, 5 (no load)
    MIGRATION_INPUT_STAGE=4 python Data_Migration/tools/pipeline.py --load --records Students:2085 --yes
    MIGRATION_INPUT_STAGE=4 python Data_Migration/tools/pipeline.py --load --first 10 --yes

Every step also writes its section in MIGRATED_ITEMS_LOGS.md (core/runlog.py). TEST only until Bilal says LIVE.
"""
import argparse
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core import runlog                                             # noqa: E402

TOOLS = Path(__file__).resolve().parent


def step(n, title, args):
    print(f"\n===== {n}. {title} =====", flush=True)
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    script = args[0] if "/" in args[0] else str(TOOLS / args[0])
    r = subprocess.run([sys.executable, "-u", script] + args[1:], env=env, text=True,
                       encoding="utf-8", capture_output=True)
    print((r.stdout or "")[-3000:], (r.stderr or "")[-2000:], flush=True)
    if r.returncode:
        raise SystemExit(f"step {n} ({args[0]}) failed — pipeline stopped")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--load", action="store_true", help="also load into Monday (steps 3–4)")
    ap.add_argument("--records", help="Contacts:24,Students:2049,… (with --load)")
    ap.add_argument("--first", type=int, help="first N families (with --load)")
    ap.add_argument("--yes", action="store_true", help="really write to Monday")
    ap.add_argument("--allow-missing-headers", action="store_true", help="TEST only (Students Application 1–10)")
    a = ap.parse_args()

    step(0, "board structure vs guide", [str(TOOLS.parent / "tests" / "structure_verification.py")]
         + (["--strict"] if a.load else []))       # a load stops if a board differs from the guide
    step(1, "column schema", ["build_schema.py"])
    step(2, "schema check (data mismatch filter)", ["schema_check.py"])
    if a.load:
        sel = (["--records", a.records] if a.records else []) + (["--first", str(a.first)] if a.first else [])
        if not sel:
            raise SystemExit("--load needs --records or --first (a full load waits for Bilal's go).")
        step(3, "load into Monday", ["migrate.py"] + sel + (["--allow-missing-headers"] if a.allow_missing_headers
                                                            else []) + (["--yes"] if a.yes else []))
        step(4, "read back + compare", ["verify_load.py"] + sel)
    step(5, "MIGRATED_ITEMS.md", ["migrated_items_report.py"])
    print("\nPipeline done → STRUCTURE_VERIFICATION.md · MIGRATED_ITEMS.md · .claude/schema/ · Data_Migration/output/schema_check/")


if __name__ == "__main__":
    with runlog.capture("pipeline.py " + " ".join(sys.argv[1:])):
        main()
