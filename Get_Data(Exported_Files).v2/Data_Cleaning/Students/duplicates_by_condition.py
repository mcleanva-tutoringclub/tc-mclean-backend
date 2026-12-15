"""Stage 3 – find and merge duplicate students using condition passes.

Reads the Stage 2 output (merged notes). Passes run in sequence; after each pass the
duplicate rows are merged into one (first non-blank value per column), and
the next pass runs on the merged result. Rows with a blank key are skipped.

Output: output/Stage_3/Duplicates_by_Conditions.csv  (duplicates found per pass)
        output/Stage_3/Duplicates_by_Conditions.md   (report)
        output/Stage_3/Final_Output.csv              (data after merging)
"""
import csv

import pandas as pd

import handler

CONDITION_PASSES = [
    ("First Name + Last Name + DOB", ["First Name", "Last Name", "DOB"]),
    ("Email + First Name", ["Email", "First Name"]),
    ("SMS Number + First Name", ["SMS Number", "First Name"]),
]
IDENT_COLUMN = "ID"

NOTE_COLUMNS = ["All Notes", "Note Author", "Note Created Date", "Note Date Modified", "Note Type"]
NOTE_DIVIDER = "\n---------------\n"


def find_duplicates(df, key_columns):
    dup_mask = df[key_columns].notna().all(axis=1) & df.duplicated(subset=key_columns, keep=False)
    return df.loc[dup_mask, key_columns + [IDENT_COLUMN]].sort_values(key_columns)


def merge_duplicate_by_key(df, key_columns, note_columns=NOTE_COLUMNS, divider=NOTE_DIVIDER):
    """Collapse rows sharing the same composite key into one row: note columns
    are joined with `divider`, every other column keeps its first non-null value."""

    def merge_group(group):
        key_values = group.name if isinstance(group.name, tuple) else (group.name,)
        merged = dict(zip(key_columns, key_values))
        for col in group.columns:
            if col in key_columns:
                continue
            if col in note_columns:
                values = [str(v).strip() for v in group[col] if pd.notna(v) and str(v).strip()]
                merged[col] = divider.join(values)
            else:
                non_null = group[col].dropna()
                merged[col] = non_null.iloc[0] if not non_null.empty else pd.NA
        return pd.Series(merged)

    has_key = df[key_columns].notna().all(axis=1)
    with_key = df[has_key].groupby(key_columns, sort=False, group_keys=False).apply(
        merge_group, include_groups=False
    )
    without_key = df[~has_key]
    return pd.concat([with_key, without_key], ignore_index=True)[df.columns]


def run_passes(df, passes=CONDITION_PASSES):
    """Returns (final_df, [(label, key_columns, duplicates, rows_before, rows_after)])."""
    current = df.copy()
    sections = []
    for label, key_columns in passes:
        duplicates = find_duplicates(current, key_columns)
        groups = len(duplicates.drop_duplicates(subset=key_columns))
        print(f"Filter: {label}: {groups} duplicate group(s), {len(duplicates)} row(s)")

        before = len(current)
        current = merge_duplicate_by_key(current, key_columns)
        sections.append((label, key_columns, duplicates, before, len(current)))
    return current, sections


def export_csv(sections, output_path):
    handler.ensure_dir(output_path.parent)
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for label, key_columns, duplicates, _before, _after in sections:
            writer.writerow([f"Filter: {label}"])
            if duplicates.empty:
                writer.writerow(["No duplicates found."])
            else:
                writer.writerow(key_columns + [IDENT_COLUMN])
                for _, group in duplicates.groupby(key_columns):
                    for _, row in group.iterrows():
                        writer.writerow([row[c] for c in key_columns] + [row[IDENT_COLUMN]])
            writer.writerow([])
            writer.writerow([])
    print(f"Exported CSV to: {output_path}")


def build_report(rows_before, rows_after, sections):
    lines = [
        "# Students – Stage 3: Duplicates by Conditions",
        "",
        f"- Input file: `Stage_2/{handler.STAGE2_CSV.name}`",
        f"- Rows: **{rows_before}** before -> **{rows_after}** after "
        f"({len(sections)} passes, applied in sequence)",
        f"- Duplicates found: `{handler.STAGE3_CSV.name}`",
        f"- Merged data: `{handler.STAGE3_FINAL_CSV.name}`",
        "",
    ]
    for label, key_columns, duplicates, before, after in sections:
        lines += [f"## Pass: {label}", ""]
        if duplicates.empty:
            lines += ["No duplicates found.", ""]
            continue

        num_groups = len(duplicates.drop_duplicates(subset=key_columns))
        lines += [
            f"Found **{num_groups}** combination(s) with duplicate records ({len(duplicates)} rows total). "
            f"Removed **{before - after}** duplicate rows ({before} -> {after}).",
            "",
        ]
        header = " | ".join(key_columns + [IDENT_COLUMN])
        sep = "|".join(["---"] * (len(key_columns) + 1))
        for _, group in duplicates.groupby(key_columns):
            title = " / ".join(str(v) for v in group.iloc[0][key_columns].tolist())
            lines += [f"### {title}", "", f"| {header} |", f"|{sep}|"]
            for _, row in group.iterrows():
                lines.append("| " + " | ".join(str(row[c]) for c in key_columns + [IDENT_COLUMN]) + " |")
            lines.append("")
    return lines


def run():
    print("=" * 60)
    print("STUDENTS - STAGE 3: Duplicates by conditions")
    print("=" * 60)

    df = handler.load_csv(handler.STAGE2_CSV)
    final_df, sections = run_passes(df)
    print(f"Rows: {len(df)} -> {len(final_df)}")

    export_csv(sections, handler.STAGE3_CSV)
    handler.write_markdown(build_report(len(df), len(final_df), sections), handler.STAGE3_MD)
    handler.export_csv(final_df, handler.STAGE3_FINAL_CSV)
    return final_df


if __name__ == "__main__":
    run()
