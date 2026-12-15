"""Pipeline pipeline – runs every stage in order.

    Stage 1  column_filter.py            -> output/Stage_1/  (keep client's columns)
    Stage 2  merge_notes.py              -> output/Stage_2/  (merge note-split rows)
    Stage 3  duplicates_by_condition.py  -> output/Stage_3/  (duplicates by conditions)
    Stage 4  clean_data.py               -> output/Stage_4/  (remove placeholders)
    Report   dimensions.py               -> output/Dimensions/
"""
import clean_data
import column_filter
import dimensions
import duplicates_by_condition
import merge_notes


def main():
    raw_df, stage1_df, required, missing = column_filter.run()
    print()
    _, stage2_df = merge_notes.run()
    print()
    results = duplicates_by_condition.run()
    flagged = sum(len(g) for _, _, groups in results for g in groups)
    print()
    stage4_in, stage4_df, removed, cells = clean_data.run()
    print()
    dimensions.run([
        ("Stage 1: Filtered Columns", raw_df, stage1_df,
         f"Kept columns listed in pipelines.csv | Required: {len(required)} | "
         f"Found: {len(required) - len(missing)} | Missing (skipped): {len(missing)}"),
        ("Stage 2: Merged Notes", stage1_df, stage2_df,
         "Note-split rows of the same record merged into one row"),
        ("Stage 3: Duplicates by Conditions", stage2_df, stage2_df,
         f"{flagged} row(s) flagged as duplicates (detect only, nothing removed)"),
        ("Stage 4: Cleaned Data", stage4_in, stage4_df,
         f"{removed} placeholder(s) "
         f"{'removed' if clean_data.REMOVE_PLACEHOLDERS else 'flagged (not removed)'} in {cells} cell(s)"),
    ], required=required, missing=missing)


if __name__ == "__main__":
    main()
