"""Stage 2 – merge note-split rows.

Ontraport exports one row per note, repeating every other column. Rows sharing
the same ID + Unique ID are collapsed into one: note columns are joined with
a divider, every other column keeps the first row's value.

Output: output/Stage_2/Merged_Notes.csv + Merged_Notes.md
"""
import pandas as pd

import handler

KEY_COLS = ["ID", "Unique ID"]
KEY_COL = "Unique ID"
NOTE_COLUMNS = ["All Notes", "Note Author", "Note Created Date", "Note Date Modified", "Note Type"]
DIVIDER = "-----------------------"
REPORT_COLS = ["Unique ID", "ID", "Primary Contact First Name", "Primary Contact Last Name"]


def find_note_duplicates(df, key_cols=KEY_COLS):
    key_cols = [c for c in key_cols if c in df.columns]
    return df[df.duplicated(subset=key_cols, keep=False)].sort_values(key_cols)


def merge_duplicate_notes(df, key_cols=KEY_COLS, note_cols=NOTE_COLUMNS, divider=DIVIDER):
    """Collapse rows sharing the same ID + Unique ID: non-note columns keep their
    first value, note columns are joined with `divider` between entries."""
    key_cols = [c for c in key_cols if c in df.columns]
    note_cols = [c for c in note_cols if c in df.columns]
    columns = list(df.columns)

    rows = []
    for name, group in df.groupby(key_cols, sort=False, dropna=False):
        key = name if isinstance(name, tuple) else (name,)
        merged = dict(zip(key_cols, key))
        first = group.iloc[0]
        for col in columns:
            if col in key_cols:
                continue
            if col in note_cols:
                values = [str(v).strip() for v in group[col] if pd.notna(v) and str(v).strip() != ""]
                merged[col] = f"\n{divider}\n".join(values)
            else:
                merged[col] = first[col]
        rows.append(merged)

    return pd.DataFrame(rows, columns=columns)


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
