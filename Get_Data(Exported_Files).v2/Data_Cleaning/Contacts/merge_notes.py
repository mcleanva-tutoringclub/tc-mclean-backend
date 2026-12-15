"""Stage 2 – merge note-split rows.

Ontraport exports one row per note, repeating every other column. Rows sharing
the same Unique ID are collapsed into one: note columns are joined with a
divider, every other column keeps the first row's value. Rows with no
Unique ID are kept as they are.

Output: output/Stage_2/Merged_Notes.csv + Merged_Notes.md
"""
import pandas as pd

import handler

KEY_COL = "Unique ID"
NOTE_COLUMNS = ["All Notes", "Note Author", "Note Created Date", "Note Date Modified", "Note Type"]
DIVIDER = "-" * 20
REPORT_COLS = ["Contact ID", "Unique ID", "First Name", "Last Name"]


def find_note_duplicates(df, key_col=KEY_COL):
    dup_mask = df[key_col].duplicated(keep=False) & df[key_col].notna()
    return df[dup_mask].sort_values(key_col)


def merge_duplicate_notes(df, key_col=KEY_COL, note_columns=NOTE_COLUMNS, divider=DIVIDER):
    note_columns = [c for c in note_columns if c in df.columns]
    df = df.reset_index(drop=True)
    seen = {}
    kept_rows = []

    for _, row in df.iterrows():
        key = row[key_col]
        if pd.isna(key):
            kept_rows.append(row)
            continue

        if key not in seen:
            base = row.copy()
            seen[key] = base
            kept_rows.append(base)
            continue

        base = seen[key]
        for col in note_columns:
            value = row[col]
            if pd.isna(value) or str(value).strip() == "":
                continue
            existing = base[col]
            if pd.isna(existing) or str(existing).strip() == "":
                base[col] = str(value)
            else:
                base[col] = f"{existing}\n{divider}\n{value}"

    return pd.DataFrame(kept_rows, columns=df.columns).reset_index(drop=True)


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
