"""Stage 3 – flag duplicate contacts using condition blocks.

Reads the Stage 2 output (merged notes). Blocks run in order; a row already flagged by an
earlier block is not flagged again by a later one. Values are compared
trimmed and case-insensitive; a row with any blank key column is skipped.

Output: output/Stage_3/Duplicates_by_Conditions.csv + Duplicates_by_Conditions.md
"""
import csv

import pandas as pd

import handler

CONDITION_BLOCKS = [
    ("Filter: First Name + Last Name + First Name (2) + Last Name (2)",
     ["First Name", "Last Name", "First Name (2)", "Last Name (2)"]),
    ("Filter: Email + Email (2)", ["Email", "Email (2)"]),
    ("Filter: SMS Number + SMS Number (2)", ["SMS Number", "SMS Number (2)"]),
]


def _block_key(row, columns):
    values = []
    for col in columns:
        value = row[col]
        if pd.isna(value) or str(value).strip() == "":
            return None
        values.append(str(value).strip().lower())
    return tuple(values)


def find_block_duplicates(df, columns, claimed):
    candidates = df.loc[~df.index.isin(claimed)].copy()
    candidates["_key"] = candidates.apply(lambda r: _block_key(r, columns), axis=1)
    valid = candidates[candidates["_key"].notna()]
    dup_mask = valid["_key"].duplicated(keep=False)
    return valid[dup_mask].sort_values("_key")


def run_blocks(df, blocks=CONDITION_BLOCKS):
    claimed = set()
    results = []
    for title, columns in blocks:
        dup_df = find_block_duplicates(df, columns, claimed)
        claimed.update(dup_df.index)
        print(f"{title}: {dup_df['_key'].nunique()} duplicate group(s), {len(dup_df)} row(s)")
        results.append((title, columns, dup_df))
    return results


def export_csv(results, output_path):
    handler.ensure_dir(output_path.parent)
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for title, _columns, dup_df in results:
            writer.writerow([title])
            data = dup_df.drop(columns=["_key"])
            if not data.empty:
                writer.writerow(data.columns.tolist())
                for _, row in data.iterrows():
                    writer.writerow(row.tolist())
            else:
                writer.writerow(["No duplicates found"])
            writer.writerow([])
            writer.writerow([])
    print(f"Exported CSV to: {output_path}")


def build_report(df, results):
    lines = [
        "# Contacts – Stage 3: Duplicates by Conditions",
        "",
        f"- Input file: `Stage_2/{handler.STAGE2_CSV.name}`",
        f"- Rows checked: **{len(df)}**",
        f"- Output file: `{handler.STAGE3_CSV.name}`",
        "",
    ]

    total_rows = 0
    for title, _columns, dup_df in results:
        groups = dup_df["_key"].nunique() if not dup_df.empty else 0
        lines += [f"## {title}", "",
                  f"- Duplicate groups: **{groups}**",
                  f"- Duplicate rows: **{len(dup_df)}**", ""]

        if not dup_df.empty:
            lines.append("| Group | Contact ID | Unique ID | First Name | Last Name | Email | SMS Number |")
            lines.append("|---|---|---|---|---|---|---|")
            group_num, last_key = 0, None
            for _, row in dup_df.iterrows():
                if row["_key"] != last_key:
                    group_num += 1
                    last_key = row["_key"]
                lines.append(
                    f"| {group_num} | {row.get('Contact ID', '')} | {row.get('Unique ID', '')} | "
                    f"{row.get('First Name', '')} | {row.get('Last Name', '')} | "
                    f"{row.get('Email', '')} | {row.get('SMS Number', '')} |"
                )
            lines.append("")
        total_rows += len(dup_df)

    lines.append(f"**Total rows flagged across all blocks: {total_rows}**")
    return lines


def run():
    print("=" * 60)
    print("CONTACTS - STAGE 3: Duplicates by conditions")
    print("=" * 60)

    df = handler.load_csv(handler.STAGE2_CSV)
    results = run_blocks(df)

    export_csv(results, handler.STAGE3_CSV)
    handler.write_markdown(build_report(df, results), handler.STAGE3_MD)
    return results


if __name__ == "__main__":
    run()
