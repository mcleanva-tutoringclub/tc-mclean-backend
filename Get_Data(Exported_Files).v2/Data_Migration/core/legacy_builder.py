"""Build Legacy Note text (rule C15) from guide tab 7 'LEGACY & SKIP' (12/09/26 rev 9), with each line's condition,
plus the guide column rules those conditions depend on (B1 #22 Dead Date, B1 #97 Best Time to Call, C13 users).

Line format: '<label>: <value>', one line per NON-BLANK value, tab-7 order, '\\n' between lines.
Dates in these lines are written MM/DD/YYYY (C15, rev 9).
Rule lines (C3/C4/C12/C20/C25) are appended by the caller at the end (tab 7 last line of each board).
"""
import csv
import re
from functools import lru_cache

import config
from core.rules import blank, legacy_note, mdy, to_date

# C13 (rev 7): only Michelle is a Monday user for the migration ('Michelle Scott' / 'Michelle' → people_map.csv)
USER_NAMES = {"michelle scott", "michelle"}


def is_user(name):
    return str(name).strip().lower() in USER_NAMES


def _date_text(v):
    d = to_date(v)
    return mdy(d) if d else str(v or "").strip()


# ── B1 #22 Dead Date ────────────────────────────────────────────────────────
def dead_date(fam):
    """Returns (date, from_did_not_enroll). 1) 'Date & Time Completed' of the family's LATEST pipeline with
    Pipeline Status = 'Closed - Lost'. 2) If none: the latest Students 'Did Not Enroll' of the family's students."""
    for p in fam.pipelines:                                     # latest first
        if p.get("Pipeline Status", "").strip() == "Closed - Lost":
            d = to_date(p.get("Date & Time Completed"))
            if d:
                return d, False
    dn = [d for d in (to_date(s.get("Did Not Enroll")) for s in fam.students) if d]
    return (max(dn), True) if dn else (None, False)


# ── B1 #97 Best Time to Call ────────────────────────────────────────────────
TIME_WORDS = {"Morning": r"\bmornings?\b", "Afternoon": r"\bafternoons?\b", "Evening/Night": r"\b(evenings?|night)\b"}


def best_time(fam):
    """Returns (label or None, raw text). From 'Web Inquiry - Best time to call', else '(old)' (latest pipeline, C9).
    1 kind found → that label; 2+ kinds → 'Multiple'; none → (None, text) → Legacy Note."""
    text = ""
    for p in fam.pipelines:
        text = p.get("Web Inquiry - Best time to call", "").strip() or p.get("Web Inquiry - Best time to call (old)", "").strip()
        if text:
            break
    if not text:
        return None, ""
    kinds = [k for k, rx in TIME_WORDS.items() if re.search(rx, text, re.I)]
    if len(kinds) == 1:
        return kinds[0], text
    if len(kinds) > 1:
        return "Multiple", text
    return None, text


# ── Leads 'Legacy Note (Family)' — tab 7 lines 1–19 (20 = rule lines) ───────
def _stage_status(row):
    st, ss = (row.get("Pipeline Stage") or "").strip(), (row.get("Pipeline Status") or "").strip()
    return f"{st} / {ss}" if (st or ss) else ""


def leads_lines(fam, has_family_db_item, older_pipeline_lines=(), package_agreed_line=None):
    """tab 7 Leads 1–19. older_pipeline_lines (line 19, C9) and package_agreed_line (line 18) are computed by the
    staging builder, because they depend on the values it loads."""
    c, lines = fam.contact or {}, []
    lines.append(("Family Status (Ontraport)", c.get("Family Status")))                               # 1
    # 2: one line per pipeline; if the family has no pipeline: Contacts 'Pipeline Stage' + 'Pipeline Status' (rev 9)
    if fam.pipelines:
        lines += [("Pipeline (Ontraport)", _stage_status(p)) for p in fam.pipelines]
    elif fam.contact:
        lines.append(("Pipeline (Ontraport)", _stage_status(c)))
    if not blank(c.get("Occupation")):                                                                # 3
        lines.append(("Title", c.get("Title")))
    lines.append(("Title (2)", c.get("Title (2)")))                                                   # 4
    lines.append(("Preferred Communication", c.get("Preferred Communication")))                       # 5
    lines.append(("Preferred Communication (2)", c.get("Preferred Communication (2)")))
    lines += [("Team Assist", p.get("Team Assist")) for p in fam.pipelines]                            # 6
    lines += [("Calendly Booking Details", p.get("Calendly Booking Details")) for p in fam.pipelines]  # 7
    for p in fam.pipelines:                                                                           # 8
        for name in re.split(r",(?![^(]*\))", p.get("Who else attended / visited? (Check all that apply):", "")):
            if name.strip() and not is_user(name):
                lines.append(("Other Staff Attending", name.strip()))
    lines += [("TCM Entry #", p.get("TCM Entry Number")) for p in fam.pipelines]                       # 9
    lines += [("TCM Entry #", s.get("TCM Entry Number")) for s in fam.students]
    lines += [("Next Steps Duration", p.get("Duration of Next Steps Meeting")) for p in fam.pipelines]  # 10
    lines += [("Next Steps Duration", s.get("PL: Duration of Next Steps Meeting")) for s in fam.students]
    lines.append(("Date Modified (Ontraport)", _date_text(c.get("Date Modified"))))                    # 11
    if fam.pipelines:                                                                                 # 12
        lines.append(("Pipeline Date Modified (Ontraport)", _date_text(fam.pipelines[0].get("Date Modified"))))
    lines.append(("Student Full Name (Ontraport)", c.get("Student Full Name")))                       # 13
    if not has_family_db_item:                                                                        # 14
        lines.append(("Contact Tags (Ontraport)", c.get("Contact Tags")))
    psd = next((p.get("Preferred Start Date") for p in fam.pipelines                                  # 15: latest
                if not blank(p.get("Preferred Start Date"))), "")                                     # pipeline with one
    lines.append(("Preferred Start Date", _date_text(psd)))
    d, from_dne = dead_date(fam)                                                                      # 16
    if from_dne:
        lines.append(("Did Not Enroll", mdy(d)))
    label, text = best_time(fam)                                                                      # 17
    if text and label is None:
        lines.append(("Best Time to Call (Ontraport)", text))
    if package_agreed_line:                                                                           # 18 (rev 9)
        lines.append(("Package Agreed (old)", package_agreed_line))
    lines += list(older_pipeline_lines)                                                               # 19 (C9, rev 9)
    return lines


# ── Student Database 'Legacy Note (Student)' — tab 7 lines 1–11 ─────────────
def tlc_text(s):
    if blank(s.get("First TLC Meeting")):
        return ""
    dur = s.get("First TLC Meeting Duration", "").strip() or s.get("First TLC Meeting Duration (text)", "").strip()
    return _date_text(s["First TLC Meeting"]) + (f" ({dur})" if dur else "")


def _score(v):
    try:
        return float(str(v).strip()) > 0
    except ValueError:
        return False


def student_db_lines(s):
    lines = [("First TLC Meeting", tlc_text(s))]                                                       # 1
    coaches = []
    for col in ("Student Success Coach", "Academic Coach"):                                           # 2
        for n in re.split(r",(?![^(]*\))", s.get(col, "")):
            if n.strip() and n.strip() not in coaches:
                coaches.append(n.strip())
    lines.append(("Success Coach (former)", ", ".join(coaches)))
    lines.append(("Program / Subject", s.get("Program / Subject")))                                    # 3
    lines.append(("Program Start Date", _date_text(s.get("Program Start Date"))))                     # 4
    lines.append(("Student Identifier (Ontraport)", s.get("Student Identifier")))                     # 5
    lines.append(("Date Modified (Ontraport)", _date_text(s.get("Date Modified"))))                    # 6
    lines.append(("Date Added (Ontraport)", _date_text(s.get("Date Added"))))                          # 7
    lines.append(("Date Student Added (Ontraport)", _date_text(s.get("Date Student Added"))))          # 8
    # 9 Student Tags: only tags removed in Michelle's review — none today → no line
    for n in (1, 2, 3):                                                                               # 10
        v = s.get(f"Essay - Ac.ACT {n}", "")
        if _score(v):
            lines.append((f"ACT Essay (actual, attempt {n})", v.strip()))
    for n in range(1, 7):                                                                             # 11
        v = s.get(f"Essay - Pr.ACT {n}", "")
        if _score(v):
            lines.append((f"ACT Essay (practice, attempt {n})", v.strip()))
    lab, raw = pronouns(s.get("Pronouns"))                                                            # 12 (rev 9)
    if lab == "Other":
        lines.append(("Pronouns", raw))
    for col in PRACTICE_5_6:                                                                          # 13 (rev 9)
        v = (s.get(col) or "").strip()
        if not v or (not col.startswith("Notes") and v in ("0", "0.0")):  # Ontraport writes 0 in empty fields
            continue
        lines.append((col, _date_text(v) if col.upper().startswith("TEST DATE") else v))
    return lines


# B2 #6 Pronouns (rev 9): 'She/Her/Hers' or 'She/Her' → She/Her · 'He/Him/His' or 'He/Him' → He/Him ·
# 'They/Them/Theirs' or 'They/Them' → They/Them (ignore case and spaces). Any other value → Other + tab 7 SD line 12.
PRONOUNS = {"she/her/hers": "She/Her", "she/her": "She/Her", "he/him/his": "He/Him", "he/him": "He/Him",
            "they/them/theirs": "They/Them", "they/them": "They/Them"}


def pronouns(raw):
    """Returns (label or None, original value)."""
    raw = (raw or "").strip()
    if not raw:
        return None, ""
    return PRONOUNS.get(re.sub(r"\s+", "", raw).lower(), "Other"), raw


# tab 7 SD line 13: the 28 practice-attempt 5–6 columns (no longer board columns, Michelle 12/6) — exact headers
# from tab 6 (Goes to LEGACY NOTE, B2 #128), without 'Essay - Pr.ACT 5/6' (they are line 11).
PRACTICE_5_6 = ([f"{k} - Pr.SAT {n}" for n in (5, 6) for k in
                 ("TEST DATE", "Composite Score", "Composite Percentile", "Reading & Writing", "Math", "Notes")]
                + [f"{k} - Pr.ACT {n}" for n in (5, 6) for k in
                   ("TEST DATE", "Composite Score", "Composite Percentile", "English", "Math", "Reading", "Science",
                    "Notes")])


# ── tab 7 NOT MIGRATED + check 20 ───────────────────────────────────────────
@lru_cache(maxsize=1)
def not_migrated():
    """[(file, export column, why)] from tab 7 'NOT MIGRATED' (49 columns)."""
    out, on = [], False
    with open(config.LEGACY_SKIP_CSV, encoding="utf-8-sig", newline="") as f:
        for r in csv.reader(f):
            if r and r[0].startswith("NOT MIGRATED"):
                on = True
                continue
            if on and len(r) >= 4 and r[0] in ("Contacts", "Pipelines", "Students") and r[1].strip().isdigit():
                out.append((r[0], r[2].strip(), r[3].strip()))
    return out


def not_migrated_lines(file, row):
    """Check 20: a column marked 'Always empty', 'Always No' or 'Empty test field' that HAS a value in this export
    → '<export column>: <value>' for that record's Legacy Note (the caller logs UNKNOWN_VALUE)."""
    lines = []
    for f, col, why in not_migrated():
        if f != file or not any(w in why for w in ("Always empty", "Always 'No'", "Empty test field")):
            continue
        v = (row.get(col) or "").strip()
        if not v or ("Always 'No'" in why and v.lower() == "no"):
            continue
        lines.append((col, v))
    return lines


def subitem_lines(s):
    return [("First TLC Meeting", tlc_text(s))]                                                        # 1 (2 = C20, 3 = C12)


def note(lines, rule_lines=()):
    return legacy_note(list(lines) + list(rule_lines))
