# Pipeline – Structure

Cleans the Ontraport **Pipelines** export in 4 stages. This folder is fully
independent of `Contacts/` and `Students/`: it has its own code, data, rules and
outputs.

## How to run

```bash
python Data_Cleaning/Pipeline/main.py          # runs Stage 1 -> 4, then the Dimensions report
python Data_Cleaning/Pipeline/column_filter.py # or run a single stage on its own
```

Each stage reads the previous stage's output file, so run the stages in order
the first time. Paths are resolved from this folder, so you can run it from any
directory.

## Folder layout

```
Pipeline/
├── main.py                     Runs every stage in order + Dimensions report
├── handler.py                  Shared helpers: all file paths, load/save functions
├── column_filter.py            Stage 1 – keep the client's columns
├── merge_notes.py              Stage 2 – merge note-split rows
├── duplicates_by_condition.py  Stage 3 – flag duplicates by conditions
├── clean_data.py               Stage 4 – flag (or remove) placeholders
├── dimensions.py               Report – rows/columns per stage, required-column check
├── Pipelines_Data.csv          INPUT: raw export (replaced automatically when a new file is put in ../../Imported_Ontraport_Files/ - it is moved here)
├── pipelines.csv               INPUT: client's required columns (one name per line)
├── STRUCTURE.md                This file
├── legacy/                     Old scripts and old outputs (reference only)
└── output/
    ├── Stage_1/   Filtered_Columns.csv, Filtered_Columns.md
    ├── Stage_2/   Merged_Notes.csv, Merged_Notes.md
    ├── Stage_3/   Duplicates_by_Conditions.csv, Duplicates_by_Conditions.md
    ├── Stage_4/   Cleaned_Data.csv, Cleaned_Data.md, Flagged_Placeholders.csv
    └── Dimensions/ Dimensions.csv, Dimensions.md, Required_Columns_Check.csv
```

## Stages

### Stage 1 – Filtered Columns (`column_filter.py`)

| | |
|---|---|
| Input | `Pipelines_Data.csv` + `pipelines.csv` |
| Output | `output/Stage_1/Filtered_Columns.csv` / `.md` |

- Keeps only the columns listed in `pipelines.csv`, in the client's order.
- Each whole line of `pipelines.csv` is one column name, because names can
  contain commas.
- Names are matched leniently, ignoring surrounding spaces and quote characters.
- A required column that isn't in the data is skipped, printed as a warning, and
  flagged in the Dimensions report.
- Rows are not changed.

### Stage 2 – Merged Notes (`merge_notes.py`)

| | |
|---|---|
| Input | `output/Stage_1/Filtered_Columns.csv` |
| Output | `output/Stage_2/Merged_Notes.csv` / `.md` |

- Ontraport exports one row per note and repeats every other column, so rows
  that share the same **`ID` + `Unique ID`** are merged into one row.
- The 5 note columns stay separate: `All Notes`, `Note Author`,
  `Note Created Date`, `Note Date Modified` and `Note Type`. Each one lists its
  values joined with a `-----------------------` divider.
- Every other column keeps the first row's value.
- The `.md` report lists every merged record and how many rows were merged.

### Stage 3 – Duplicates by Conditions (`duplicates_by_condition.py`)

| | |
|---|---|
| Input | `output/Stage_2/Merged_Notes.csv` |
| Output | `output/Stage_3/Duplicates_by_Conditions.csv` / `.md` |

- **Detect only. No rows are removed.**
- Condition blocks run in priority order:
  - **Block A:** Primary Contact Email + Secondary Contact Email.
  - **Block B:** Primary Contact First Name + Last Name + Secondary Contact
    First Name + Last Name.
  - **Block C:** (Primary SMS **or** Home Phone **or** Address) **and**
    (Secondary SMS **or** Home Phone **or** Address). Matches are linked into
    groups.
- Values are compared trimmed and case-insensitive. Blank values never match.
- A row already flagged by an earlier block is excluded from later blocks.
- In the CSV, each block section has: Group number, Unique ID, ID, Primary
  Contact First/Last Name, Web Inquiry - Student Name, Date Added, and the
  block's own fields.

### Stage 4 – Cleaned Data (`clean_data.py`)

| | |
|---|---|
| Input | `output/Stage_2/Merged_Notes.csv` (Stage 3 only flags, so it doesn't change the data) |
| Output | `output/Stage_4/Cleaned_Data.csv` / `.md` + `Flagged_Placeholders.csv` |

- Finds unfilled Ontraport merge tags. Only these listed tags are handled:
  `[firstname]`, `[lastname]`, `[email]`, `[sms]`, `[add1]`, `[add2]`, `[city]`,
  `[state]`, `[zip]`, `[country]` and `[uniqueid]`, plus their `…2` versions such
  as `[lastname2]`.
- Real bracketed text, e.g. `[4/12]` in a note, is never touched. Unknown
  `[tags]` are listed in the report for review.
- **Current mode: FLAG ONLY** (`REMOVE_PLACEHOLDERS = False` at the top of
  `clean_data.py`). The data is not changed, and `Cleaned_Data.csv` equals the
  input.
- `Flagged_Placeholders.csv` has one row per cell: record IDs (`ID`,
  `Unique ID`), column, placeholder, original value, the value after removal,
  the action, and a Check column (`OK` means only the tag would be removed).
- To turn removal on, set `REMOVE_PLACEHOLDERS = True`:
  - `[add2]` becomes blank.
  - `[lastname2]Lindeman` becomes `Lindeman`, so real data is always kept.
  - The record file becomes `Removed_Placeholders.csv`.

### Report – Dimensions (`dimensions.py`)

Output goes to `output/Dimensions/`:

- **`Dimensions.csv` / `.md`:** a table per stage with Before (rows x columns),
  After, Dropped Rows, Dropped Columns and Notes. The `.md` also lists the names
  of the dropped columns and the IDs of dropped rows, e.g. `1525 (x2)` for a
  record that lost 2 note-split rows.
- **`Required_Columns_Check.csv`:** every required column from `pipelines.csv`,
  marked `FOUND` or `MISSING - SKIPPED`. Found columns show the data column they
  matched; missing ones show the closest name in the data as a hint.

## `handler.py` – shared settings

All paths live here: the data file, the keep-list, every stage's output file,
and `ROW_ID_COL = "ID"`, which is used to identify rows in the reports. To
rename an output or point to a new data file, change it only here.

## `legacy/` – old version (reference only)

These are the scripts and outputs from before the restructure. They are not
used by `main.py` and **won't run as they are**: they read the old file names
`Pipeline_Data.csv` / `pipelines.xlsx`.

| File | What it was |
|---|---|
| `handler.py`, `main.py` | Old 2-stage version. Stage 1 filtered columns and merged notes; Stage 2 ran blocks A/B/C. The logic now lives in `column_filter.py`, `merge_notes.py` and `duplicates_by_condition.py`. |
| `stage2.py` | Ran the old Stage 2 on its own, and also wrote a color-coded `2stage_duplicate_filter.xlsx`. That Excel writer (`write_block_duplicate_excel` in `legacy/handler.py`) isn't used in the new version. |
| `main_test.py` | Scratch file for printing a CSV. |
| `1stage_column_filter_with_notest.csv` / `.md` | Old Stage 1 output (from the old Excel data). |
| `2stage_duplicate_filter.csv` / `.md` | Old Stage 2 output (from the old Excel data). |

The current Stages 2 and 3 produce exactly the same results as this old logic
on the same data; this was verified when the code was moved. Delete `legacy/`
once it's no longer needed.
