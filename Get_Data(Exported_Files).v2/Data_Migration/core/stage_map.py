"""C17 · STAGE MAP for the Leads 'Stage' column (guide tab 4, rows 1–19) — the base of the Leads board groups.

Guide text (verbatim header): "rows 1–18: check top to bottom, the FIRST match wins. Then always apply row 19.
In rows 3–12, 'Pipeline Stage' and 'Pipeline Status' are the Pipelines columns of the family's LATEST pipeline
(rule C9)."
C9: "'Latest pipeline' = the one with the latest Pipelines 'Date & Time Initiated' (if blank: latest Pipelines
'Date Added'). Stage, dates and single values come from the latest pipeline; if it is blank there, use the next
latest that has a value."
→ 'Pipeline Stage' and 'Pipeline Status' are each taken from the latest pipeline, or the next latest that has
  that value (each value on its own).

stage_for_family(fam) / stage_for_orphan() return a StageResult with the stage, the Aged Date (row 19) and a
trace of the row that decided it, so every family's grouping can be checked.
"""
from dataclasses import dataclass, field

import config
from core.rules import blank, is_bulk_import, to_date, unix_to_date

ENROLLED = {"Current Student", "Past Student", "Graduate"}
# Row 19: "the Stage found is Lead, Inquiry Call Booked, Inquiry Completed, Evaluation Scheduled, Evaluation
# Completed – Results Meeting Not Yet Scheduled, Results Meeting Scheduled or Results Meeting Completed – Decision Pending"
ACTIVE = ("Lead", "Inquiry Call Booked", "Inquiry Completed", "Evaluation Scheduled",
          "Evaluation Completed – Results Meeting Not Yet Scheduled", "Results Meeting Scheduled",
          "Results Meeting Completed – Decision Pending")


@dataclass
class StageResult:
    stage: str
    row: int                       # C17 row that decided the stage (1–18)
    aged_date: object = None       # set when row 19 applied ('Aged Date' column)
    row19: bool = False
    detail: dict = field(default_factory=dict)


def c9_value(pipelines, column):
    """C9: value from the latest pipeline; if blank there, the next latest that has a value.
    pipelines must be LATEST FIRST (core.families)."""
    for p in pipelines:
        v = (p.get(column) or "").strip()
        if v:
            return v, p.get("ID")
    return "", None


def evaluation_date(students):
    """Row 9 note: the family's Leads 'Evaluation Date(s)' = earliest Students 'Assessment 1', else
    'Assessment 1 old', among the family's students (B1 #18)."""
    ds = []
    for s in students:
        d = to_date(s.get("Assessment 1")) or to_date(s.get("Assessment 1 old"))
        if d:
            ds.append(d)
    return min(ds) if ds else None


def rows_3_to_12(stage, status, eval_date):
    """Rows 3–12 for one ('Pipeline Stage', 'Pipeline Status') pair. Returns (stage, row) or (None, None)."""
    if stage == "Enrolled" or status == "Closed - Won":                                   # row 3
        return "Enrolled", 3
    if stage == "Delayed enrollment":                                                      # row 4
        return "Maybe Later", 4
    if stage == "Did not proceed" or status == "Closed - Lost":                           # row 5
        return "Dead", 5
    if stage == "Gameplan meeting" and status == "Done":                                   # row 6
        return "Results Meeting Completed – Decision Pending", 6
    if stage == "Gameplan meeting":                                                        # row 7
        return "Results Meeting Scheduled", 7
    if stage in ("Assessment", "Practice test", "Trial hour") and status == "Done":       # row 8
        return "Evaluation Completed – Results Meeting Not Yet Scheduled", 8
    if stage in ("Assessment", "Practice test", "Trial hour"):                            # row 9 (rev 9)
        # "Pending (or any status other than Done) = not done yet. Do NOT look at the evaluation date: Michelle (12/6)
        #  asked to go by Pending / Done because evaluations are sometimes cancelled."
        return "Evaluation Scheduled", 9
    if stage == "Inquiry Qualified":                                                       # row 10
        return "Inquiry Completed", 10
    if stage == "Lead call (Booked In)":                                                   # row 11
        return "Inquiry Call Booked", 11
    if stage == "Inbound lead (Not booked)":                                               # row 12
        return "Lead", 12
    return None, None


def last_activity_date(contact, pipelines, students):
    """Row 19 LAST ACTIVITY DATE = the latest of: Contacts 'Last Activity'; Pipelines 'Last Activity' of the family's
    pipelines; Students 'Last Activity' of the family's students; Pipelines 'Date & Time Initiated' and Pipelines
    'Date Added' of the family's pipelines (ignore 'Date Added' = 2022-04-07, rule C5); every date inside the stacked
    'Note Created Date' cells of the family's Contacts, Pipelines and Students rows.
    None found → Contacts 'Date Added (Unix)' (rule C4)."""
    dates = []
    if contact is not None:
        dates.append(to_date(contact.get("Last Activity")))
    for p in pipelines:
        dates += [to_date(p.get("Last Activity")), to_date(p.get("Date & Time Initiated"))]
        added = to_date(p.get("Date Added"))
        dates.append(None if (added and is_bulk_import("Pipelines", added)) else added)
    for s in students:
        dates.append(to_date(s.get("Last Activity")))
    for file, rows in (("Contacts", [contact] if contact is not None else []), ("Pipelines", pipelines),
                       ("Students", students)):
        sep = config.NOTE_SEPARATOR[file].strip()
        for row in rows:
            dates += [to_date(part.strip()) for part in (row.get("Note Created Date") or "").split(sep)]
    dates = [d for d in dates if d]
    if dates:
        return max(dates)
    return unix_to_date(contact.get("Date Added (Unix)")) if contact is not None else None


def apply_row_19(result, contact, pipelines, students):
    """Row 19 (always applied after rows 1–18)."""
    if result.stage in ACTIVE:
        la = last_activity_date(contact, pipelines, students)
        result.detail["last_activity"] = la
        if la and (config.MIGRATION_DATE - la).days > 60:
            result.detail["stage_before_row19"] = result.stage
            result.stage, result.aged_date, result.row19 = "Aged Prospect", la, True
    return result


def stage_for_family(fam):
    c = fam.contact
    family_status = (c.get("Family Status") or "").strip()
    ev = evaluation_date(fam.students)
    stage_v, stage_pid = c9_value(fam.pipelines, "Pipeline Stage")
    status_v, status_pid = c9_value(fam.pipelines, "Pipeline Status")
    detail = {"pipeline_stage": stage_v, "pipeline_stage_from": stage_pid, "pipeline_status": status_v,
              "pipeline_status_from": status_pid, "evaluation_date": ev, "family_status": family_status}

    if family_status == "Event Visitor":                                                   # row 2
        res = StageResult("Event Visitor", 2, detail=detail)
    else:
        stage, row = rows_3_to_12(stage_v, status_v, ev)                                   # rows 3–12
        if not stage and not stage_v:                                                      # row 13: no pipeline, or no
            cs, cst = (c.get("Pipeline Stage") or "").strip(), (c.get("Pipeline Status") or "").strip()  # pipeline with a Stage
            detail.update(contacts_pipeline_stage=cs, contacts_pipeline_status=cst)
            stage, r = rows_3_to_12(cs, cst, ev)
            row = 13 if stage else None
        if not stage:                                                                      # row 14
            sales = (c.get("Sales Stage") or "").strip()
            stage = {"Qualified Lead": "Inquiry Completed", "New Prospect": "Lead", "Closed - Won": "Enrolled",
                     "Closed - Lost": "Dead"}.get(sales)                                   # rev 9: + Closed - Lost
            row = 14 if stage else None
            detail["sales_stage"] = sales
        if not stage and (any(s.get("Student Status") in ENROLLED for s in fam.students)
                          or family_status in ("Current", "Past")):                        # row 15
            stage, row = "Enrolled", 15
        if not stage and family_status in ("Lost", "Do Not Pursue"):                       # row 16 (rev 9: + DNP)
            stage, row = "Dead", 16
        if not stage and family_status == "Inquiry":                                       # row 17
            stage, row = "Inquiry Completed", 17
        if not stage:                                                                      # row 18 (Lead or blank)
            stage, row = "Lead", 18
            if family_status not in ("Lead", ""):
                detail["row18_unexpected_family_status"] = family_status
        res = StageResult(stage, row, detail=detail)
    return apply_row_19(res, c, fam.pipelines, fam.students)


def stage_for_orphan():
    """Row 1: orphan item (C19) → Needs Review (not an active stage, so row 19 never changes it)."""
    return StageResult("Needs Review", 1)


# ── C23 · STUDENT STAGE MAP (subitem 'Student Stage', rev 9) ────────────────
EVAL_STAGES = ("Assessment", "Practice test", "Trial hour")
GT = ("Gameplan", "Trial or Assessment")


def family_pipeline_stage(fam):
    """'Pipeline Stage' / 'Pipeline Status' for C23: the family's LATEST pipeline (C9, each value on its own); if the
    family has no pipeline with a 'Pipeline Stage': Contacts 'Pipeline Stage' + 'Pipeline Status'.
    Orphan students (C19) have none → ('', '')."""
    if fam is None:
        return "", ""
    stage_v, _ = c9_value(fam.pipelines, "Pipeline Stage")
    if stage_v:
        return stage_v, c9_value(fam.pipelines, "Pipeline Status")[0]
    c = fam.contact or {}
    return (c.get("Pipeline Stage") or "").strip(), (c.get("Pipeline Status") or "").strip()


def student_stage(student_status, pipeline_stage, pipeline_status):
    """C23 rows 1–14, first match wins. Returns (Student Stage, row, fallback) — fallback=True → log STAGE_FALLBACK
    (rows 12–14); row 14 also writes 'Student Status: <value>' in the subitem's Legacy Note (as rule C12)."""
    ss, ps, pst = (student_status or "").strip(), (pipeline_stage or "").strip(), (pipeline_status or "").strip()
    if ss in ENROLLED:                                                                        # 1
        return "Enrolled", 1, False
    if ss == "Lost":                                                                          # 2
        return "Dead", 2, False
    if ps == "Did not proceed" or pst == "Closed - Lost":                                     # 3
        return "Dead", 3, False
    if ps == "Delayed enrollment":                                                            # 4
        return "Maybe Later", 4, False
    lead = ss in ("Lead", "")
    if lead and ps == "Lead call (Booked In)":                                                # 5
        return "Inquiry Call Booked", 5, False
    if lead and ps == "Inquiry Qualified":                                                    # 6
        return "Inquiry Completed", 6, False
    if lead:                                                                                  # 7
        return "Lead", 7, False
    if ss in GT and ps in EVAL_STAGES and pst == "Done":                                      # 8
        return "Evaluation Completed – Results Meeting Not Yet Scheduled", 8, False
    if ss in GT and ps in EVAL_STAGES:                                                        # 9
        return "Evaluation Scheduled", 9, False
    if ss in GT and ps == "Gameplan meeting" and pst == "Done":                               # 10
        return "Results Meeting Completed – Decision Pending", 10, False
    if ss in GT and ps == "Gameplan meeting":                                                 # 11
        return "Results Meeting Scheduled", 11, False
    if ss == "Gameplan":                                                                      # 12
        return "Results Meeting Completed – Decision Pending", 12, True
    if ss == "Trial or Assessment":                                                           # 13
        return "Evaluation Completed – Results Meeting Not Yet Scheduled", 13, True
    return "Dead", 14, True                                                                   # 14
