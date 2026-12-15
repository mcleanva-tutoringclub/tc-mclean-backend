"""Show which Monday IDs are still missing in each board's model.py.

    python Data_Migration/tools/check_ids.py
"""
import importlib.util
from pathlib import Path

MIGRATION_DIR = Path(__file__).resolve().parent.parent
MODELS = ["Leads_Pipeline/model.py", "Leads_Pipeline/model_subitems.py", "Student_Database/model.py",
          "Family_Database/model.py", "Test_Scores/model.py", "College_Planning/model.py"]


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    total = 0
    for rel in MODELS:
        m = load(MIGRATION_DIR / rel)
        missing = m.missing_ids()
        total += len(missing)
        print(f"{rel:<36} {m.BOARD['name']:<28} missing IDs: {len(missing)}")
    print(f"\nTotal missing: {total}" + ("  — fill them after the boards are built (guide Step 4)." if total else
                                       "  — all IDs filled."))


if __name__ == "__main__":
    main()
