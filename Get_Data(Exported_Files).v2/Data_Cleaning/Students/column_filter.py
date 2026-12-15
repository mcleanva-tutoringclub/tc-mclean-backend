"""Stage 1 – keep only the columns the client listed in students.csv.

Column names are matched exactly first, then ignoring quotes/whitespace,
then case-insensitively.

Output: output/Stage_1/Filtered_Columns.csv + Filtered_Columns.md
"""
import handler


def filter_columns(df, wanted_columns):
    """Return (filtered_df, missing) keeping the client's column order."""
    available = list(df.columns)
    selected, missing = [], []
    for col in wanted_columns:
        if col in available:
            selected.append(col)
            continue
        norm_col = handler.normalize(col)
        match = next((ac for ac in available if handler.normalize(ac) == norm_col), None)
        if match is None:
            match = next((ac for ac in available
                          if handler.normalize(ac).lower() == norm_col.lower()), None)
        if match is not None:
            selected.append(match)
        else:
            missing.append(col)

    if missing:
        print(f"Warning: {len(missing)} requested column(s) not found in source data:")
        for m in missing:
            print(f"  - {m}")

    return df[selected], missing


def build_report(source_df, filtered_df, missing, sync=()):
    lines = [
        "# Students – Stage 1: Filtered Columns",
        "",
        f"- Source file: `{handler.DATA_FILE.name}`",
        f"- Column keep-list: `{handler.FILTER_COLUMNS_FILE.name}`",
        f"- Rows: **{len(source_df)}**",
        f"- Source columns: **{source_df.shape[1]}**",
        f"- Columns kept: **{filtered_df.shape[1]}**",
        f"- Columns dropped: **{source_df.shape[1] - filtered_df.shape[1]}**",
        f"- Output file: `{handler.STAGE1_CSV.name}`",
        "",
        "## Requested columns not found in source data",
        "",
    ]
    lines += [f"- {m}" for m in missing] if missing else ["None"]
    lines += ["", "## Columns kept", ""]
    lines += [f"{i}. {c}" for i, c in enumerate(filtered_df.columns, 1)]
    lines += ["", "## Input files (Imported_Ontraport_Files check)", ""]
    lines += [f"- {m}" for m in sync] if sync else ["Not checked."]
    return lines


def run():
    print("=" * 60)
    print("STUDENTS - STAGE 1: Column filter")
    print("=" * 60)

    sync = handler.sync_imports()
    df = handler.load_data()
    wanted = handler.load_filter_columns()
    filtered_df, missing = filter_columns(df, wanted)
    print(f"Columns: {df.shape[1]} -> {filtered_df.shape[1]} | Rows: {len(filtered_df)}")

    handler.export_csv(filtered_df, handler.STAGE1_CSV)
    handler.write_markdown(build_report(df, filtered_df, missing, sync), handler.STAGE1_MD)
    return df, filtered_df, wanted, missing


if __name__ == "__main__":
    run()
