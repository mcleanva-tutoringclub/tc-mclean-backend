"""Stage 1 – keep only the columns the client listed in pipelines.csv.

Output: output/Stage_1/Filtered_Columns.csv + Filtered_Columns.md
"""
import handler


def filter_columns(df, wanted_columns):
    """Return (filtered_df, missing) keeping the client's column order."""
    lookup = {handler.normalize(c): c for c in df.columns}
    selected, missing = [], []
    for wanted in wanted_columns:
        actual = lookup.get(handler.normalize(wanted))
        if actual is not None:
            selected.append(actual)
        else:
            missing.append(wanted)

    if missing:
        print(f"Warning: {len(missing)} requested column(s) not found in source data:")
        for m in missing:
            print(f"  - {m}")

    return df[selected], missing


def build_report(source_df, filtered_df, missing, sync=()):
    lines = [
        "# Pipeline – Stage 1: Filtered Columns",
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
    print("PIPELINE - STAGE 1: Column filter")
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
