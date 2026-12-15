# Students – Structure

Cleans the Ontraport **Students** export in 4 stages. This folder is fully
independent of `Contacts/` and `Pipeline/`: it has its own code, data, rules and
outputs.

## How to run

```bash
python Data_Cleaning/Students/main.py          # runs Stage 1 -> 4, then the Dimensions report
python Data_Cleaning/Students/column_filter.py # or run a single stage on its own
```

Each stage reads the previous stage's output file, so run the stages in order
the first time. Paths are resolved from this folder, so you can run it from any
directory.

## Folder layout

```
Students/
├── main.py                     Runs every stage in order + Dimensions report
├── handler.py                  Shared helpers: all file paths, load/save functions
├── column_filter.py            Stage 1 – keep the client's columns
├── merge_notes.py              Stage 2 – merge note-split rows
├── duplicates_by_condition.py  Stage 3 – find AND merge duplicates by conditions
├── clean_data.py               Stage 4 – flag (or remove) placeholders
├── dimensions.py               Report – rows/columns per stage, required-column check
├── Students_Data.csv           INPUT: raw export (replaced automatically when a new file is put in ../../Imported_Ontraport_Files/ - it is moved here)
├── students.csv                INPUT: client's required columns (one name per line)
├── STRUCTURE.md                This file
├── legacy/                     Old scripts and old outputs (reference only)
└── output/
    ├── Stage_1/   Filtered_Columns.csv, Filtered_Columns.md
    ├── Stage_2/   Merged_Notes.csv, Merged_Notes.md
    ├── Stage_3/   Duplicates_by_Conditions.csv, Duplicates_by_Conditions.md, Final_Output.csv
    ├── Stage_4/   Cleaned_Data.csv, Cleaned_Data.md, Flagged_Placeholders.csv
    └── Dimensions/ Dimensions.csv, Dimensions.md, Required_Columns_Check.csv
```

## Stages

### Stage 1 – Filtered Columns (`column_filter.py`)

| | |
|---|---|
| Input | `Students_Data.csv` + `students.csv` |
| Output | `output/Stage_1/Filtered_Columns.csv` / `.md` |

- Keeps only the columns listed in `students.csv`, in the client's order.
- Each whole line of `students.csv` is one column name. Names can contain commas
  and can be very long, such as the consent-form texts.
- The file is read as UTF-8, falling back to cp1252.
- Names are matched exactly first, then ignoring quotes and spaces, then
  case-insensitively.
- A required column that isn't in the data is skipped, printed as a warning, and
  flagged in the Dimensions report. Currently that's `Admission Type 1` to `10`,
  which aren't in the export.
- Rows are not changed.

### Stage 2 – Merged Notes (`merge_notes.py`)

| | |
|---|---|
| Input | `output/Stage_1/Filtered_Columns.csv` |
| Output | `output/Stage_2/Merged_Notes.csv` / `.md` |

- Ontraport exports one row per note and repeats every other column, so rows
  that share the same **`Unique ID`** are merged into one row.
- The 5 note columns stay separate: `All Notes`, `Note Author`,
  `Note Created Date`, `Note Date Modified` and `Note Type`. Each one lists its
  values joined with a `---------------` divider.
- Every other column keeps its first non-blank value.
- Rows with no `Unique ID` are kept as they are.
- The `.md` report lists every merged record and how many rows were merged.

### Stage 3 – Duplicates by Conditions (`duplicates_by_condition.py`)

| | |
|---|---|
| Input | `output/Stage_2/Merged_Notes.csv` |
| Output | `output/Stage_3/Duplicates_by_Conditions.csv` / `.md` + **`Final_Output.csv`** |

- **Unlike Contacts and Pipeline, this stage MERGES duplicates.**
- Passes run in sequence, and each pass runs on the result of the previous one:
  1. First Name + Last Name + DOB
  2. Email + First Name
  3. SMS Number + First Name
- After each pass, matching rows are merged into one: every column keeps its
  first non-blank value, and note columns are joined.
- Rows with a blank key value are skipped.
- `Duplicates_by_Conditions.csv` lists the duplicates found in each pass.
- `Final_Output.csv` is the data after merging.

### Stage 4 – Cleaned Data (`clean_data.py`)

| | |
|---|---|
| Input | `output/Stage_3/Final_Output.csv` |
| Output | `output/Stage_4/Cleaned_Data.csv` / `.md` + `Flagged_Placeholders.csv` |

- Finds unfilled Ontraport merge tags. Only these listed tags are handled:
  `[firstname]`, `[lastname]`, `[email]`, `[sms]`, `[add1]`, `[add2]`, `[city]`,
  `[state]`, `[zip]`, `[country]` and `[uniqueid]`, plus their `…2` versions such
  as `[lastname2]`.
- Real bracketed text, e.g. `[4/12]` in a note, is never touched. Unknown
  `[tags]` are listed in the report for review.
- Most hits here are inside the form prefill links in the
  `Family Information & Emergency Release Form` column, e.g. `add2=[add2]`.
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
- **`Required_Columns_Check.csv`:** every required column from `students.csv`,
  marked `FOUND` or `MISSING - SKIPPED`. Found columns show the data column they
  matched; missing ones show the closest name in the data as a hint.

## `handler.py` – shared settings

All paths live here: the data file, the keep-list, every stage's output file,
`STAGE4_INPUT_CSV` (= Stage 3 `Final_Output.csv`), and `ROW_ID_COL = "ID"`,
which is used to identify rows in the reports. To rename an output or point to
a new data file, change it only here.

## `legacy/` – old version (reference only)

These are the scripts and outputs from before the restructure. They are not
used by `main.py` and **won't run as they are**: they expect `students.xlsx`, or
data files next to them in `legacy/`.

| File | What it was |
|---|---|
| `handler.py`, `main.py` | Old 2-stage version. Stage 1 filtered columns and merged notes by Unique ID; Stage 2 ran the 3 merge passes. The logic now lives in `column_filter.py`, `merge_notes.py` and `duplicates_by_condition.py`. |
| `Test.py` | Scratch file printing the shapes of the old output CSVs. |
| `1Stage_Output.csv`, `1Stage_Notes_Duplicate_Removal.md` | Old Stage 1 output (from the old Excel data). |
| `2Stage_Duplicates_Found.csv`, `2Stage_Final_Output.csv`, `2Stage_Report.md` | Old Stage 2 output (from the old Excel data). |

The current Stages 2 and 3 produce exactly the same results as this old logic
on the same data; this was verified when the code was moved. Delete `legacy/`
once it's no longer needed.
