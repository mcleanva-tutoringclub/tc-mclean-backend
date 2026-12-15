"""BUILD SCHEMA — writes one file per kind of value into the schema folder (config.SCHEMA_DIR = .claude/schema/).

    python Data_Migration/tools/build_schema.py

Each schema file says WHAT a column may hold: the allowed values (+ accepted spellings / old names), the Ontraport
columns that must hold that kind of value, and the Monday columns they load into. core/schema.py reads them;
tools/schema_check.py uses them to find every item whose cell holds something else (e.g. a school name in 'Grade
Level', a district in 'School Name', a marketing source in 'School District').

Every list comes from the guide (rev 9) — never typed by hand:
  • board labels  → the generated models (guide B tabs)        • School / State → tab 11 OPTION LISTS (option_lists)
  • Student Status / Family Status / Pipeline Stage / Status → the values the stage rules C17 / C23 handle
  • Staff (Owner, Academic Coach) → the names found in the export (people are mapped in the People pass)
Run again after a guide or board change; the folder is rebuilt from scratch (only the *.json files and README).
"""
import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import config                                                       # noqa: E402
from core import option_lists                                       # noqa: E402
from core.readers import read_all                                   # noqa: E402
from tools.monday_setup import load_model                           # noqa: E402

LEADS, SUB, SD = "Leads_Pipeline/model.py", "Leads_Pipeline/model_subitems.py", "Student_Database/model.py"


def labels(rel, column):
    m = load_model(rel)
    return list(next(c for c in m.COLUMNS if c["name"] == column)["labels"])


def schema(key, name, holds, values, columns, monday, aliases=None, source="", strict=True):
    """strict=True: a value of a checked column MUST be in values/aliases. strict=False ('detect'): the column is free
    text — only a value that belongs to ANOTHER schema (wrong column) is flagged."""
    return key, {"name": name, "what_it_holds": holds, "source_of_the_list": source,
                 "checked_columns": columns, "monday_columns": monday,
                 "values": values, "aliases": aliases or {}}


def col(file, column, mode="strict"):
    return {"file": file, "column": column, "mode": mode}


def main():
    data = read_all()
    contacts_states = [c for c in data["Contacts"].columns if c == "State" or c.startswith("State (")]
    staff = sorted({str(x).strip() for f, c in (("Students", "Owner"), ("Pipelines", "Owner"),
                                                 ("Students", "Academic Coach"))
                    for x in data[f][c].dropna() if str(x).strip()})
    school_alias = dict(option_lists.OLD_SCHOOL_NAMES)                     # old name (lower) → label
    school_alias.update({k: next(iter(v)) for k, v in option_lists._BY_NAME.items()   # name / name in brackets
                         if len(v) == 1 and k not in school_alias})                     # → one label only
    state_alias = {k.lower(): v for k, v in option_lists.US_CODES.items()}
    state_alias.update(option_lists.STATE_WORDS)
    sources = list(dict.fromkeys(labels(LEADS, "Source - How did you first hear about us?")
                                 + labels(LEADS, "Source (Family Form)")))

    S = dict([
        schema("school", "School", "A school name (one of the 221 School labels).",
               option_lists.SCHOOLS,
               [col("Students", "School Name"), col("Pipelines", "Web Inquiry - School", "detect")],
               ["Leads Pipeline — Subitems · School", "Student Database · School"], school_alias,
               "guide tab 11 Part A1 + Part A1b (old names)"),
        schema("grade_level", "Grade Level", "A grade: Pre-Kindergarten … 12, College …, Other.",
               labels(SD, "Grade Level"),
               [col("Students", "Grade Level"), col("Pipelines", "Web Inquiry - Grade levels", "detect")],
               ["Leads Pipeline — Subitems · Grade Level", "Student Database · Grade Level"], {},
               "Student Database board labels (guide B2)"),
        schema("school_district", "School District", "A school district code (APS, FCPS …), Private, N/A or Other.",
               labels(SD, "School District"), [col("Students", "School District")],
               ["Student Database · School District"], {}, "Student Database board labels (guide B2)"),
        schema("state", "State", "A US state / D.C. / Other (66 State labels).",
               option_lists.STATES, [col("Contacts", c) for c in contacts_states]
               + [col("Students", "Primary Contact State", "detect"), col("Students", "Secondary Contact State", "detect")],
               ["Leads Pipeline · Primary State", "Leads Pipeline · Secondary State"], state_alias,
               "guide tab 11 Part A2 + B1 #53 'What to do'"),
        schema("marketing_source", "Marketing source", "How the family heard about us (Source labels).",
               sources, [col("Pipelines", "Imported Marketing Source", "detect"),
                         col("Students", "Family Imported Marketing Source", "detect")],
               ["Leads Pipeline · Source - How did you first hear about us?", "Leads Pipeline · Source (Family Form)"],
               {}, "Leads Pipeline board labels (guide B1)"),
        schema("student_status", "Student Status (Ontraport)", "The Ontraport student status that rule C23 maps.",
               ["Current Student", "Past Student", "Graduate", "Lost", "Lead", "Gameplan", "Trial or Assessment"],
               [col("Students", "Student Status")], ["Leads Pipeline — Subitems · Student Stage (via C23)"], {},
               "rule C23 rows 1–13 (core/stage_map.py)"),
        schema("family_status", "Family Status (Ontraport)", "The Ontraport family status that rules C17 / C18 use.",
               ["Lead", "Inquiry", "Current", "Past", "Lost", "Do Not Pursue", "Event Visitor", "Partner"],
               [col("Contacts", "Family Status")], ["Leads Pipeline · Stage (via C17)", "Family Database · Family Status"],
               {}, "rule C17 rows 2, 15–18 + C18 Partner (core/stage_map.py)"),
        schema("pipeline_stage", "Pipeline Stage (Ontraport)", "An Ontraport pipeline stage that rule C17 maps.",
               ["Inbound lead (Not booked)", "Lead call (Booked In)", "Inquiry Qualified", "Assessment",
                "Practice test", "Trial hour", "Gameplan meeting", "Enrolled", "Did not proceed", "Delayed enrollment"],
               [col("Pipelines", "Pipeline Stage"), col("Contacts", "Pipeline Stage")],
               ["Leads Pipeline · Stage (via C17)"], {}, "rule C17 rows 3–12 (core/stage_map.py)"),
        schema("pipeline_status", "Pipeline Status (Ontraport)", "An Ontraport pipeline status that rule C17 maps.",
               ["Pending", "Done", "Closed - Won", "Closed - Lost"],
               [col("Pipelines", "Pipeline Status"), col("Contacts", "Pipeline Status")],
               ["Leads Pipeline · Stage (via C17)"], {}, "rule C17 rows 3–12 (core/stage_map.py)"),
        schema("staff", "Staff (owner / academic coach)", "A staff member's name (People columns, mapped later).",
               staff, [col("Students", "Owner"), col("Pipelines", "Owner"), col("Students", "Academic Coach")],
               ["People columns (EMPTY in TEST — People pass)"], {}, "names found in the export (not a guide list)"),
        schema("packages", "Packages", "A package label (Planned / Recommended / Purchased).",
               labels(LEADS, "Packages Recommended"), [],
               ["Leads Pipeline · Planned Packages / Packages Recommended / Package Purchased"], {},
               "Leads Pipeline board labels (guide B1) — used to spot a package in a wrong column"),
    ])

    out = config.SCHEMA_DIR
    out.mkdir(parents=True, exist_ok=True)
    for p in out.glob("*.json"):
        p.unlink()
    for key, s in S.items():
        s["generated"] = f"{datetime.now():%m/%d/%Y %H:%M} by Data_Migration/tools/build_schema.py"
        (out / f"{key}.json").write_text(json.dumps(s, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    R = ["# Column schema — what each column may hold", "",
         "Generated by `Data_Migration/tools/build_schema.py` (do not edit by hand — rebuild it). One JSON file per "
         "kind of value. `tools/schema_check.py` reads these files and flags every record whose cell holds something "
         "else, so that item can be targeted and corrected in Monday later.", "",
         "**How a cell is checked**", "",
         "- `strict` column: the value must be one of `values` (or an `aliases` spelling / old name). Anything else "
         "is flagged: **COLUMN_MISMATCH** when the value belongs to another schema (e.g. a school in *Grade Level*), "
         "**PERSON_NAME** when it is a student / guardian / staff name, else **NOT_IN_SCHEMA**.",
         "- `detect` column (free text): only a value that belongs to another schema is flagged.",
         "- At load time the loader still follows the guide: a value that is not a label → blank + Legacy Note + "
         "UNKNOWN_VALUE (C12); the log detail now names the schema the value looks like.", "",
         "| File | Holds | Values | Checked Ontraport columns | Monday columns |", "|---|---|---|---|---|"]
    for key, s in S.items():
        cols = "<br>".join(f"{c['file']} · {c['column']} ({c['mode']})" for c in s["checked_columns"]) or "—"
        R.append(f"| `{key}.json` | {s['what_it_holds']} | {len(s['values'])} (+{len(s['aliases'])} aliases) | "
                 f"{cols} | {'<br>'.join(s['monday_columns'])} |")
    (out / "README.md").write_text("\n".join(R) + "\n", encoding="utf-8")
    print(f"→ {out}  ({len(S)} schema files)")


if __name__ == "__main__":
    main()
