"""Dimensions report – rows and columns before/after every stage, plus a check
that every required column (client keep-list) was found in the data.

Output: output/Dimensions/Dimensions.csv               (summary table)
        output/Dimensions/Required_Columns_Check.csv   (every required column: FOUND / MISSING)
        output/Dimensions/Dimensions.md                (all of the above + dropped columns / rows)
"""
import difflib
from collections import Counter

import pandas as pd

import handler

REQUIRED_CHECK_CSV = handler.DIMENSIONS_DIR / "Required_Columns_Check.csv"
FOUND = "FOUND"
MISSING = "MISSING - SKIPPED"

TABLE_COLUMNS = ["Stage", "Before (Rows x Columns)", "After (Rows x Columns)",
                 "Dropped Rows", "Dropped Columns", "Notes"]


def _md(value):
    """Make a value safe for a markdown table cell."""
    return str(value).replace("\n", " ").replace("|", "\\|")


def _shape(df):
    return f"{df.shape[0]} x {df.shape[1]}"


def _summary_row(stage, before, after, note=""):
    return {
        "Stage": stage,
        "Before (Rows x Columns)": _shape(before),
        "After (Rows x Columns)": _shape(after),
        "Dropped Rows": before.shape[0] - after.shape[0],
        "Dropped Columns": before.shape[1] - after.shape[1],
        "Notes": note,
    }


def _dropped_columns(before, after):
    kept = set(after.columns)
    return [c for c in before.columns if c not in kept]


def _id_text(value):
    text = str(value).strip()
    return text[:-2] if text.endswith(".0") else text


def _dropped_row_ids(before, after):
    """IDs that lost rows in a stage, e.g. "123 (x2)" (None if no ID column)."""
    col = handler.ROW_ID_COL
    if col not in before.columns or col not in after.columns:
        return None
    lost = Counter(_id_text(v) for v in before[col].dropna())
    lost.subtract(Counter(_id_text(v) for v in after[col].dropna()))
    return [f"{k} (x{n})" if n > 1 else k for k, n in lost.items() if n > 0]


def build_required_check(required, missing, raw_df, stage1_df):
    """One row per required column, in the client's order, marked FOUND or MISSING.
    Found columns show the data column they matched; missing ones show the
    closest column name in the data (a hint to check, not an automatic match)."""
    missing_set = set(missing)
    matched = iter(stage1_df.columns)
    raw_columns = list(raw_df.columns)
    rows = []
    for i, name in enumerate(required, 1):
        if name in missing_set:
            close = difflib.get_close_matches(name, raw_columns, n=1, cutoff=0.6)
            rows.append({"#": i, "Required Column": name, "Status": MISSING,
                         "Matched Data Column": "", "Closest Column in Data": close[0] if close else ""})
        else:
            rows.append({"#": i, "Required Column": name, "Status": FOUND,
                         "Matched Data Column": next(matched), "Closest Column in Data": ""})
    return pd.DataFrame(rows)


def _required_section(check):
    missing = check[check["Status"] == MISSING]
    lines = [
        "## Stage 1: Required Columns Check",
        "",
        f"- Required (client list): **{len(check)}**",
        f"- Found in data: **{len(check) - len(missing)}**",
        f"- **Missing – skipped: {len(missing)}**",
        f"- Full list: `{REQUIRED_CHECK_CSV.name}`",
        "",
    ]
    if missing.empty:
        lines += ["All required columns were found.", ""]
        return lines
    lines += ["### ⚠ Missing (skipped) required columns", "",
              "| # | Required Column | Closest Column in Data |", "|---|---|---|"]
    for _, row in missing.iterrows():
        lines.append(f"| {row['#']} | {_md(row['Required Column'])} | {_md(row['Closest Column in Data'] or '—')} |")
    lines.append("")
    return lines


def build_report(stages, summary, check=None):
    lines = [
        f"# {handler.BASE_DIR.name} – Dimensions",
        "",
        "| " + " | ".join(TABLE_COLUMNS) + " |",
        "|" + "---|" * len(TABLE_COLUMNS),
    ]
    for _, row in summary.iterrows():
        lines.append("| " + " | ".join(_md(row[c]) for c in TABLE_COLUMNS) + " |")
    lines.append("")

    if check is not None:
        lines += _required_section(check)

    for stage, before, after, _note in stages:
        cols = _dropped_columns(before, after)
        ids = _dropped_row_ids(before, after)
        lines += [f"## {stage}", "", f"### Dropped columns ({len(cols)})", ""]
        lines += [f"{i}. {c}" for i, c in enumerate(cols, 1)] if cols else ["None"]
        lines += ["", f"### Dropped rows ({before.shape[0] - after.shape[0]})", ""]
        if ids is None:
            lines.append(f"`{handler.ROW_ID_COL}` column not available to list rows.")
        elif ids:
            lines.append(f"{handler.ROW_ID_COL}: " + ", ".join(ids))
        else:
            lines.append("None")
        lines.append("")
    return lines


def run(stages, required=None, missing=None):
    """stages: list of (stage name, before_df, after_df, note).
    required / missing: Stage 1 keep-list and the names not found in the data."""
    print("=" * 60)
    print(f"{handler.BASE_DIR.name.upper()} - DIMENSIONS")
    print("=" * 60)

    rows = [_summary_row(name, before, after, note) for name, before, after, note in stages]
    rows.append(_summary_row("Overall (Raw -> Final)", stages[0][1], stages[-1][2]))
    summary = pd.DataFrame(rows, columns=TABLE_COLUMNS)
    print(summary.drop(columns=["Notes"]).to_string(index=False))

    check = None
    if required is not None:
        check = build_required_check(required, missing or [], stages[0][1], stages[0][2])
        n_missing = int((check["Status"] == MISSING).sum())
        print(f"\nRequired columns: {len(check)} | Found: {len(check) - n_missing} | "
              f"MISSING (skipped): {n_missing}")
        for name in check.loc[check["Status"] == MISSING, "Required Column"]:
            print(f"  [MISSING] {name}")
        handler.export_csv(check, REQUIRED_CHECK_CSV)

    handler.export_csv(summary, handler.DIMENSIONS_CSV)
    handler.write_markdown(build_report(stages, summary, check), handler.DIMENSIONS_MD)
    return summary
