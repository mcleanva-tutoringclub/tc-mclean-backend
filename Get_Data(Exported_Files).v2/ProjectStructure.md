# Project Structure

Ontraport data → cleaned in **Data_Cleaning** → migrated in **Data_Migration**.

```
Get_Data(Exported_Files).v2/
├── .claude/                     Claude project memory + task tracker (read first in a new chat)
├── .env                         PRIVATE: MONDAY_API_TOKEN (git-ignored; Claude has no access)
├── .env.example                 Format of .env
├── .gitignore
├── ProjectStructure.md          This file
├── requirements.txt             Python packages
├── Imported_Ontraport_Files/    FEED: latest Ontraport exports + client column lists
├── Data_Cleaning/               Stage 1–4 cleaning, one independent folder per dataset
│   ├── Contacts/
│   ├── Pipeline/
│   └── Students/
└── Data_Migration/              Migration work (target structure, relationships, scripts)
```

---

## 1. `Imported_Ontraport_Files/` – the feed for Stage 1

This folder is where **new exports** go. Each cleaning folder already has its
own data files, and those are used by default. When a new export is placed here,
Stage 1 picks it up automatically:

- **File is here:** it is **moved** into the cleaning folder, replacing the old
  file, and the new data is used. The move works like this: copy, check the
  copy matches the original byte for byte, then delete the file from
  `Imported_Ontraport_Files/`. The next run won't copy the same file again.
- **File is not here:** the file already in the cleaning folder is used.
- **File is identical to the current one:** nothing is copied, and the
  duplicate is deleted from `Imported_Ontraport_Files/`.
- **Copy check fails:** the import is left in place and a WARNING is printed.

This check (`sync_imports()` in each folder's `handler.py`) runs at the start of
Stage 1, so `main.py` always runs it first. Its results are printed and recorded
under "Input files" in `output/Stage_1/Filtered_Columns.md`.
`Imported_Ontraport_Files/` is empty again after a successful run.

There are two kinds of file:

- **Data exports (`*_Data.csv`):** the raw records exported from Ontraport.
- **Column lists (`contacts.csv`, `pipelines.csv`, `students.csv`):** the columns
  the client wants to keep, one column name per line.

| Put in `Imported_Ontraport_Files/` (either name) | What it is | Replaces (Stage 1 input) |
|---|---|---|
| `Contacts_Data.csv` or `Contact_Data.csv` | Contacts export (families / guardians) | `Data_Cleaning/Contacts/Contacts_Data.csv` |
| `contacts.csv` or `contact.csv` | Client's required Contacts columns | `Data_Cleaning/Contacts/contacts.csv` |
| `Pipelines_Data.csv` or `Pipeline_Data.csv` | Pipelines export (leads / opportunities) | `Data_Cleaning/Pipeline/Pipelines_Data.csv` |
| `pipelines.csv` or `pipeline.csv` | Client's required Pipeline columns | `Data_Cleaning/Pipeline/pipelines.csv` |
| `Students_Data.csv` or `Student_Data.csv` | Students export (one row per student) | `Data_Cleaning/Students/Students_Data.csv` |
| `students.csv` or `student.csv` | Client's required Students columns | `Data_Cleaning/Students/students.csv` |

The accepted names are set in `IMPORT_FILES` in each folder's `handler.py`.

### Updating with a new import

1. Put the new export file(s) in `Imported_Ontraport_Files/`. You can add only
   the files that changed; the others keep using the existing data.
2. Run each folder. Stage 1 moves the new files in and uses them:
   ```bash
   python Data_Cleaning/Contacts/main.py
   python Data_Cleaning/Pipeline/main.py
   python Data_Cleaning/Students/main.py
   ```
3. Check the console line or the "Input files" section of
   `output/Stage_1/Filtered_Columns.md`. It says `NEW import moved` or
   `using existing file` for each file.
4. Check `output/Dimensions/Required_Columns_Check.csv` in each folder. It flags
   any column from the client list that is missing in the new export.

**Note:** a moved import replaces the old file in the cleaning folder, and the
import is deleted from `Imported_Ontraport_Files/`. Neither the old data file nor
the import is kept anywhere else, so keep your own copy of an export if you may
need it again.

Things to know about these files:

- The exports start with a UTF-8 BOM. The code handles it by reading them with
  `utf-8-sig`.
- Each line of a column list is one full column name. Names can contain commas,
  so the lists are not parsed as normal CSV.
- Ontraport exports one row per note, so a record appears several times when it
  has several notes. Stage 2 merges these rows back into one.

---

## 2. `Data_Cleaning/` – Stages 1–4

There are three independent folders: `Contacts/`, `Pipeline/` and `Students/`.
Each one has its own code, rules and outputs, and nothing is shared between them.

| Stage | Script | What it does | Output |
|---|---|---|---|
| 1 | `column_filter.py` | Keep only the client's columns | `output/Stage_1/Filtered_Columns.csv` / `.md` |
| 2 | `merge_notes.py` | Merge note-split rows of the same record into one | `output/Stage_2/Merged_Notes.csv` / `.md` |
| 3 | `duplicates_by_condition.py` | Find duplicates by conditions (Contacts and Pipeline only flag them; Students merges them) | `output/Stage_3/Duplicates_by_Conditions.csv` / `.md` |
| 4 | `clean_data.py` | Flag template placeholders such as `[add2]` and `[lastname2]` (flag only for now) | `output/Stage_4/Cleaned_Data.csv` / `.md`, `Flagged_Placeholders.csv` |
| Report | `dimensions.py` | Rows and columns per stage, plus the required-column check | `output/Dimensions/` |

- **Final cleaned data:** `Data_Cleaning/<Folder>/output/Stage_4/Cleaned_Data.csv`.
  This is the input for migration.
- **Details per folder:** see `Data_Cleaning/<Folder>/STRUCTURE.md`.

---

## 3. `Data_Migration/` – migration (in progress)

Follows the client-approved **Developer Migration Guide**
(`Data_Migration/migrationCriteria/TC_McLean_Developer_Migration_Guide/`). Full layout and how to
fill in the Monday IDs: `Data_Migration/README.md`.

| Item | Contents |
|---|---|
| `migrationCriteria/` | Developer Migration Guide (source of truth), Final Monday Boards, Field Mapping, chat summary |
| `Leads_Pipeline/`, `Student_Database/`, `Family_Database/`, `Test_Scores/`, `College_Planning/` | One folder per Monday board. Its `model.py` has every column from the guide, with empty board, group, view and column ID slots |
| `core/` | Shared migration code: rules C1–C22, readers, families, Monday value formats, API client, log/crosswalk |
| `config.py` | Paths, API and run settings (TEST/LIVE, dry run, migration date) |
| `tools/` | `build_models.py` (regenerate the models from the guide) · `check_ids.py` (missing IDs) |
| `InputData/` | The 3 final exports to migrate |
| `output/` | Staging tables, crosswalk, migration log, review files |
| `RelationShip.md` · `datatypes.md` · `monday_web_search.md` · `MondayStructure.md` | Reference notes |

---

## 4. `.claude/` – memory for Claude

Project memory, so any new Claude chat continues from the same point:
- `.claude/CLAUDE.md`: project overview, sources of truth, rules, where things are.
- `.claude/TASKS.md`: progress tracker (done / to do / blocked).
- `.claude/memory/`: rules digest, verified data facts, open questions, user preferences.

---

## Data flow

```
Ontraport export
   │
   ▼
Imported_Ontraport_Files/            (new *_Data.csv / column lists, when available)
   │  Stage 1 moves a new file in automatically (then deletes it here);
   │  if none, the folder's existing file is used
   ▼
Data_Cleaning/<Folder>/              Stage 1 → 2 → 3 → 4
   │
   ▼
Data_Cleaning/<Folder>/output/Stage_4/Cleaned_Data.csv
   │
   ▼
Data_Migration/                      (relationships, target structure, migration scripts)
```
