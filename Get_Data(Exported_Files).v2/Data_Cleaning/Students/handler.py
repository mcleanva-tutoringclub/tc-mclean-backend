"""Shared helpers for the Students pipeline: paths, loading, saving."""
import csv
import filecmp
import shutil
from pathlib import Path

import pandas as pd

# ── Paths ───────────────────────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "Students_Data.csv"       # raw export
FILTER_COLUMNS_FILE = BASE_DIR / "students.csv"  # client's column keep-list (cp1252)

OUTPUT_DIR = BASE_DIR / "output"
STAGE1_DIR = OUTPUT_DIR / "Stage_1"
STAGE2_DIR = OUTPUT_DIR / "Stage_2"
STAGE3_DIR = OUTPUT_DIR / "Stage_3"
STAGE4_DIR = OUTPUT_DIR / "Stage_4"

STAGE1_CSV = STAGE1_DIR / "Filtered_Columns.csv"
STAGE1_MD = STAGE1_DIR / "Filtered_Columns.md"
STAGE2_CSV = STAGE2_DIR / "Merged_Notes.csv"
STAGE2_MD = STAGE2_DIR / "Merged_Notes.md"
STAGE3_CSV = STAGE3_DIR / "Duplicates_by_Conditions.csv"
STAGE3_MD = STAGE3_DIR / "Duplicates_by_Conditions.md"
STAGE3_FINAL_CSV = STAGE3_DIR / "Final_Output.csv"   # data after duplicates merged
STAGE4_INPUT_CSV = STAGE3_FINAL_CSV   # data after Stage 3 merged duplicates
STAGE4_CSV = STAGE4_DIR / "Cleaned_Data.csv"
STAGE4_MD = STAGE4_DIR / "Cleaned_Data.md"

DIMENSIONS_DIR = OUTPUT_DIR / "Dimensions"
DIMENSIONS_CSV = DIMENSIONS_DIR / "Dimensions.csv"
DIMENSIONS_MD = DIMENSIONS_DIR / "Dimensions.md"

ROW_ID_COL = "ID"   # used to list dropped rows


# ── New imports ─────────────────────────────────────────────────────────────
# If a new export is placed in Imported_Ontraport_Files/, it is moved here
# (replacing the current file) before Stage 1: copied, verified, then deleted
# from the imports folder so it isn't copied again next run. If no import is
# there, the file already in this folder is used. First matching name wins.
IMPORT_DIR = BASE_DIR.parent.parent / "Imported_Ontraport_Files"
IMPORT_FILES = {
    DATA_FILE: ['Students_Data.csv', 'Student_Data.csv'],
    FILTER_COLUMNS_FILE: ['students.csv', 'student.csv'],
}


def sync_imports(import_files=None):
    """Move any new import into this folder. Returns one message per file.

    The import is copied, the copy is verified byte-for-byte, and only then is
    the import deleted. If verification fails, the import is left in place."""
    messages = []
    for target, names in (import_files or IMPORT_FILES).items():
        source = next((IMPORT_DIR / n for n in names if (IMPORT_DIR / n).is_file()), None)
        if source is None:
            state = "using existing file" if target.exists() else "MISSING - no file here or in imports"
            msg = f"{target.name}: no new import -> {state}"
        elif target.exists() and filecmp.cmp(source, target, shallow=False):
            source.unlink()
            msg = (f"{target.name}: import identical to current file -> using existing file "
                   f"(removed Imported_Ontraport_Files/{source.name})")
        else:
            shutil.copy2(source, target)
            if filecmp.cmp(source, target, shallow=False):
                source.unlink()
                msg = (f"{target.name}: NEW import moved from Imported_Ontraport_Files/{source.name} "
                       f"(copied, verified, removed from imports)")
            else:
                msg = (f"{target.name}: WARNING copy of Imported_Ontraport_Files/{source.name} "
                       f"did not verify - import kept, please check")
        print(msg)
        messages.append(msg)
    return messages


# ── Helpers ─────────────────────────────────────────────────────────────────
def ensure_dir(path):
    Path(path).mkdir(parents=True, exist_ok=True)


def load_data(csv_path=DATA_FILE):
    return pd.read_csv(csv_path, encoding="utf-8-sig", low_memory=False)


def load_csv(csv_path):
    return pd.read_csv(csv_path, low_memory=False)


def load_filter_columns(csv_path=FILTER_COLUMNS_FILE):
    """Read the client's keep-list: one column name per line (names may contain
    commas, so each whole line is one name). UTF-8, falling back to cp1252."""
    try:
        text = Path(csv_path).read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        text = Path(csv_path).read_text(encoding="cp1252")
    names = [line.strip() for line in text.splitlines()]
    return [n for n in names if n]


def normalize(name):
    return str(name).strip().strip('"').strip()


def export_csv(df, output_path):
    ensure_dir(Path(output_path).parent)
    df.to_csv(output_path, index=False)
    print(f"Exported CSV to: {output_path}")


def write_markdown(lines, output_path):
    ensure_dir(Path(output_path).parent)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Exported report to: {output_path}")
