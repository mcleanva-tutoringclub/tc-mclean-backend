"""Read the 3 exports (rule C1) and run the guide Step 5 checks."""
import pandas as pd

import config
from core.rules import tidy


class InputError(RuntimeError):
    """Step 5 failed — stop and tell Bilal."""


def read_export(file):
    """C1 + C2: read every column as TEXT (no type conversion), blanks as '', tidy every cell."""
    path = config.INPUT_FILES[file]
    if not path.exists():
        raise InputError(f"{file}: input file not found: {path}")
    if path.suffix.lower() in (".xlsx", ".xls"):
        df = pd.read_excel(path, dtype=str, keep_default_na=False)
    else:
        df = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig", low_memory=False)
    df.columns = [str(c) for c in df.columns]          # headers exactly as in the file
    return df.apply(lambda col: col.map(tidy))


def check_headers(df, file, required_headers):
    """Step 5: every required header must exist (missing → stop). Extra columns are ignored."""
    missing = [h for h in required_headers if h not in df.columns]
    if missing:
        raise InputError(f"{file}: {len(missing)} required header(s) missing — stop and tell Bilal: {missing}")


def check_unique_ids(df, file):
    """Step 5: the record ID must be unique (a repeat means duplicate removal was not run → stop)."""
    col = config.RECORD_ID[file]
    if col not in df.columns:
        raise InputError(f"{file}: record ID column {col!r} missing")
    dup = df[col][df[col].duplicated(keep=False) & (df[col] != "")]
    if not dup.empty:
        raise InputError(f"{file}: {dup.nunique()} repeated {col!r} value(s) — duplicate removal not run. "
                         f"Stop and tell Bilal. e.g. {list(dup.unique()[:5])}")


def read_all(required_headers=None):
    """Read and check all 3 exports. required_headers: {file: [headers]} (guide tab 6)."""
    data = {}
    for file in config.INPUT_FILES:
        df = read_export(file)
        if required_headers and file in required_headers:
            check_headers(df, file, required_headers[file])
        check_unique_ids(df, file)
        data[file] = df
    return data
