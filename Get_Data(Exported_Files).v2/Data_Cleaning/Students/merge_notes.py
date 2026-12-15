"""Stage 2 – merge note-split rows.

Ontraport exports one row per note, repeating every other column. Rows sharing
the same Unique ID are collapsed into one: note columns are joined with a
divider, every other column keeps its first non-blank value. Rows with no
Unique ID are kept as they are.

Output: output/Stage_2/Merged_Notes.csv + Merged_Notes.md
"""
import pandas as pd

import handler

KEY_COL = "Unique ID"
NOTE_COLUMNS = ["All Notes", "Note Author", "Note Created Date", "Note Date Modified", "Note Type"]
DIVIDER = "\n---------------\n"
REPORT_COLS = ["Unique ID", "ID", "First Name", "Last Name"]


def find_note_duplicates(df, key_col=KEY_COL):
    dup_mask = df[key_col].notna() & df[key_col].duplicated(keep=False)
    return df[dup_mask].sort_values(key_col)


def merge_duplicate_notes(df, key_col=KEY_COL, note_columns=NOTE_COLUMNS, divider=DIVIDER):
    """Collapse rows sharing the same Unique ID: note columns are joined with
    `divider`, every other column keeps its first non-null value."""
    note_columns = [c for c in note_columns if c in df.columns]

    def merge_group(group):
        merged = {key_col: group.name}
        for col in group.columns:
            if col == key_col:
                continue
            if col in note_columns:
                values = [str(v).strip() for v in group[col] if pd.notna(v) and str(v).strip()]
                merged[col] = divider.join(values)
            else:
                non_null = group[col].dropna()
                merged[col] = non_null.iloc[0] if not non_null.empty else pd.NA
        return pd.Series(merged)

    has_id = df[key_col].notna()
    with_id = df[has_id].groupby(key_col, sort=False, group_keys=False).apply(
        merge_group, include_groups=False
    )
    without_id = df[~has_id]
    return pd.concat([with_id, without_id], ignore_index=True)[df.columns]


def build_report(before_df, merged_df, dup_df):
    groups = dup_df.groupby(KEY_COL, sort=True)
    cols = [c for c in REPORT_COLS if c in dup_df.columns]
    lines = [
        f"# {handler.BASE_DIR.name} – Stage 2: Merged Notes",
        "",
        f"- Input file: `Stage_1/{handler.STAGE1_CSV.name}`",
        f"- Rows before: **{len(before_df)}**",
        f"- Rows after: **{len(merged_df)}**",
        f"- Rows removed by merge: **{len(before_df) - len(merged_df)}**",
        f"- Records that had note-split rows: **{groups.ngroups}** ({len(dup_df)} rows)",
        f"- Output file: `{handler.STAGE2_CSV.name}`",
        "",
    ]
    if groups.ngroups:
        lines += ["## Merged records", "",
                  "| " + " | ".join(cols + ["Rows Merged"]) + " |",
                  "|" + "---|" * (len(cols) + 1)]
        for _, group in groups:
            first = group.iloc[0]
            lines.append("| " + " | ".join(str(first[c]) for c in cols) + f" | {len(group)} |")
    return lines


def run():
    print("=" * 60)
    print(f"{handler.BASE_DIR.name.upper()} - STAGE 2: Merge notes")
    print("=" * 60)

    df = handler.load_csv(handler.STAGE1_CSV)
    dup_df = find_note_duplicates(df)
    merged_df = merge_duplicate_notes(df)
    print(f"Rows: {len(df)} -> {len(merged_df)} "
          f"({dup_df[KEY_COL].nunique()} records had note-split rows)")

    handler.export_csv(merged_df, handler.STAGE2_CSV)
    handler.write_markdown(build_report(df, merged_df, dup_df), handler.STAGE2_MD)
    return df, merged_df


if __name__ == "__main__":
    run()
