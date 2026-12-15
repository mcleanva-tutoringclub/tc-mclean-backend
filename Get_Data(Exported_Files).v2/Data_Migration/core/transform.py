"""Staging values for every board — each column implemented from its Developer Guide row (B1, B1b, B2, B3, B4, B5).

Every value is computed from the Ontraport exports only (never from Monday). Column names are the exact guide names.
Status/Dropdown values are matched to the board's labels (C12): a value that is not a label → column blank +
Legacy Note line '<Ontraport field name>: <value>' + UNKNOWN_VALUE. Text / Long Text over 2,000 characters → C22.
People columns are empty in TEST (C13). MIRROR / FORMULA / LINK / EMPTY columns are never written here
(links are written in load step L6).

Each build_* returns a Staged record: item name, group, {column name: value}, Legacy-Note rule lines, extra Updates.
"""
import html
import re
from dataclasses import dataclass, field

import config
from core import ids, legacy_builder as LB, option_lists, rules, schema, stage_map
from core.labels import parse_sources

ENROLLED = ids.ENROLLED


@dataclass
class Staged:
    board: str
    key: str                                    # ontraport id / item key
    name: str
    group: str = None
    values: dict = field(default_factory=dict)  # Monday column name → value
    rule_lines: list = field(default_factory=list)   # (label, value) appended to the Legacy Note (C3/C4/C12/C20)
    updates: list = field(default_factory=list)      # (date or None, body) — C16 / C22


class Ctx:
    """Shared context: models, final labels per column (same plan the board was built with), IDs, logger."""

    def __init__(self, models, label_plans, fams, log):
        self.models, self.labels, self.fams, self.log = models, label_plans, fams, log
        self.account, self.lead_created = ids.account_ids(fams)
        self.student_id = ids.student_ids(fams)
        self.col = {rel: {c["name"]: c for c in m.COLUMNS} for rel, m in models.items()}

    def label_list(self, rel, column):
        plan = self.labels[rel].get(column)
        return plan["labels"] if plan else self.col[rel][column]["labels"]


# ── small helpers ───────────────────────────────────────────────────────────
def v(row, col):
    return (row.get(col) or "").strip() if row else ""


def first(*values):
    for x in values:
        if not rules.blank(x):
            return str(x).strip()
    return ""


def c9(pipelines, col):
    """C9: value from the latest pipeline, else the next latest that has a value."""
    for p in pipelines:
        if v(p, col):
            return v(p, col)
    return ""


def sources(ctx, rel, column):
    return parse_sources(ctx.col[rel][column]["source"])


def rows_for(fam, file):
    return {"Contacts": [fam.contact] if fam.contact else [], "Pipelines": fam.pipelines, "Students": fam.students}[file]


def in_order(ctx, fam, rel, column, log_conflict=True):
    """'First non-blank value, in the order of column 7 (Contacts value first; copies only fill blanks — rule C8)'."""
    vals = []
    for file, col in sources(ctx, rel, column):
        for r in rows_for(fam, file):
            if v(r, col):
                vals.append((file, col, v(r, col)))
    if not vals:
        return ""
    if log_conflict and vals[0][0] == "Contacts":
        for file, col, x in vals[1:]:
            if file != "Contacts" and x.lower() != vals[0][2].lower():
                ctx.log("7", "Contacts", fam.contact_id, "CONFLICT",
                        f"{column}: Contacts value kept; {file} '{col}' differs", field=column, value=x)
                break
    return vals[0][2]


def label(ctx, st, rel, column, value, field_name):
    """C12 for one value: label (case-insensitive) or None (+ Legacy line + UNKNOWN_VALUE)."""
    if rules.blank(value):
        return None
    lab = rules.match_label(value, ctx.label_list(rel, column))
    if lab is None:
        st.rule_lines.append((field_name, value))
        ctx.log("7", st.board, st.key, "UNKNOWN_VALUE", f"{column}: not a label" + schema.hint(column, value),
                field=column, value=value)                     # + where the value seems to belong (core/schema.py)
    return lab


def labels_multi(ctx, st, rel, column, parts, field_name):
    out = []
    for p in parts:
        lab = label(ctx, st, rel, column, p, field_name)
        if lab and lab not in out:
            out.append(lab)
    return out


def date_or_none(x):
    return rules.to_date(x)


def bad_value(ctx, st, field_name, raw, why):
    """C25: a value that fails its pre-check → column left out, '<Ontraport field name>: <value>' in the Legacy Note,
    log INVALID_FORMAT. The record itself is always created."""
    st.rule_lines.append((field_name, raw))
    ctx.log("7", st.board, st.key, "INVALID_FORMAT", why, field=field_name, value=raw)


def date_value(ctx, st, field_name, raw):
    """C4 + C25: export date → date; a non-blank value that is not a date (e.g. '2-30-2023') → Legacy Note + log."""
    d = rules.to_date(raw)
    if d is None and not rules.blank(raw):
        bad_value(ctx, st, field_name, str(raw).strip(), "C4: not a date")
    return d


def email_value(ctx, st, field_name, raw):
    """B tabs 'Trim + lower-case' + C25 pre-check (one '@' with a dot after it, no spaces) on the ORIGINAL value."""
    raw = rules.tidy(raw) if raw else ""
    if not raw:
        return None
    if not rules.valid_email(raw):
        bad_value(ctx, st, field_name, raw, "C25: not a valid email")
        return None
    return rules.email(raw)


def num(x, zero=("0",)):
    n = rules.number(x, zero)
    return n or None


def phone_value(ctx, st, column, raw):
    """C3: the digits are loaded as computed; if Monday rejects them the loader moves the value to the Legacy Note.
    A value with NO digits at all (e.g. 'na') has nothing to load → '<column name>: <value>' + INVALID_FORMAT (C3/C25)
    so it is never lost."""
    p, _ok = rules.phone(raw)
    if not p and not rules.blank(raw):
        bad_value(ctx, st, column, str(raw).strip(), "C3: phone has no digits")
    return p or None


def finish_long_texts(ctx, st, rel):
    """C22 for Text / Long Text columns."""
    for name, val in list(st.values.items()):
        c = ctx.col[rel].get(name)
        if c and c["monday_type"] in ("text", "long_text") and isinstance(val, str) and len(val) > rules.LONG_TEXT_LIMIT:
            short, full = rules.fit_long_text(val, name)
            st.values[name] = short
            st.updates.append((None, full))


# ── B1 LEADS PIPELINE (family or orphan) ────────────────────────────────────
CURRENT_INITIALS = {"MSS", "MCD", "LB", "HA", "MRD"}
SKIP_INITIALS = {"TEST", "GS TEST", "SCHEDADMIN"}
ATTENDEES = ["Mother", "Father", "Grandmother", "Grandfather", "Step-parent", "Co-parent", "Other"]
EVAL_TYPE = {"full": "Assessment", "br": "Assessment", "trial session": "Trial Hour",            # rev 9: + 'BR'
             "practice sat": "Practice Test", "practice act": "Practice Test", "practice test - other": "Practice Test"}
PEOPLE = {"michelle scott": "Michelle", "michelle": "Michelle"}


def state_label(state, city):
    """B1 #53 / #75 (rev 9): 'Distric' / 'District of Columbia' / 'DC' → D.C. · 'Va' / 'Arlingt' → Virginia ·
    'Washington' + City Arlington → Virginia · two-letter US code → that state · 'My State is not listed' → Other."""
    return option_lists.state_label(state, city)


def country_label(country, state, zipc, address):
    c = country.strip()
    if c.lower() == "unite":
        return "United States"
    if c:
        return c
    if state.strip() or zipc.strip():
        return "United States"
    return ""


def city_fix(c):
    return "McLean" if c.strip().lower() in ("mclean", "mc lean") else c.strip()


def strip_q(field_name):
    return field_name.strip().strip('"').strip()


def question_answer(field_name, answer):
    q = strip_q(field_name)
    return f"{q} {answer}" if q.endswith((":", "?")) else f"{q}: {answer}"


def other_family_members(c):
    """B1 #82: 3rd then 4th contact — one line per person with a First or Last Name."""
    fields = ["Guardian Role", "Gender", "Title", "First Name", "Last Name", "Preferred Name / Phonetic", "Email",
              "Bulk Email Status", "Email 2", "SMS Number", "Home Phone", "Address", "Address 2", "City", "State",
              "Zip Code", "Country", "Preferred Communication", "Deceased", "Company", "Occupation", "Fax",
              "Office Phone", "Birthday"]
    main = {"Guardian Role", "First Name", "Last Name", "Email", "SMS Number", "Address", "City", "State", "Zip Code"}
    people = []
    for n in (3, 4):
        g = lambda f: v(c, f"{f} ({n})")
        if not (g("First Name") or g("Last Name")):
            continue
        addr = ", ".join(x for x in [g("Address"), g("City")] if x)
        sz = " ".join(x for x in [g("State"), g("Zip Code")] if x)
        addr = ", ".join(x for x in [addr, sz] if x)
        name = " ".join(x for x in [g("First Name"), g("Last Name")] if x)
        parts = [x for x in [name, g("Email"), g("SMS Number"), addr] if x]
        line = (f"{g('Guardian Role')}: " if g("Guardian Role") else "") + " · ".join(parts)
        extra = [f"{f}: {g(f)}" for f in fields if f not in main and g(f) and g(f) != "No"]
        people.append("\n".join([line] + extra))
    return "\n".join(people)


def legacy_num(x):
    """Old Ontraport record numbers (Lead / Prospect / Student Number). '1091.0' and '1091' are the same number.
    Tab 3 DATA FACTS 'Numbers: 0 = empty' — Ontraport writes 0 in every empty number field → 0 is blank, not a number
    (test load 09 Dec 2026: 1,671 students / 1,367 + 857 families would otherwise get '0')."""
    x = (x or "").strip()
    try:
        f = float(x)
    except ValueError:
        return x
    if f == 0:
        return ""
    return str(int(f)) if f == int(f) else str(f)


def financed(x):
    """B1 #119 (rev 9): 'YTS (<n> hours)' → 'Financed (<n> hours)' (YTS is now called Financed)."""
    return re.sub(r"^\s*YTS\s*\((\d+)\s*hours?\)\s*$", r"Financed (\1 hours)", x or "", flags=re.I)


RDNP_OLD = (("Don't have availability for times needed (add text field", "Don't have availability for times needed (List days/times needed below)"),
            ("Don't have tutors for subjects needed (add text field", "Don't have tutors for subjects needed (List subject(s) below)"))


def rdnp_wording(x):
    """B1 #128 (rev 9): older wordings of 'Reason Did Not Proceed' → today's labels."""
    s = x.strip().replace("\u2019", "'")
    for old, new in RDNP_OLD:
        if s.lower().startswith(old.lower()):
            return new
    return "Moved out of area (List where moved below)" if s.lower() == "moved out of area" else x


# C9 (rev 9): Leads columns that take ONE value from the latest pipeline → an older pipeline with a different
# non-blank value gets the Legacy line 'Older pipeline <Pipelines ID> – <export column>: <value>' (tab 7 line 19).
# Not for columns where every pipeline is already kept (Stage/Status, Owner, RTM, IDs, Tags, Calendly, Team Assist,
# notes) nor 'Date Added' / 'Date Modified'.
C9_SINGLE = ["Lead Stage", "Lead Status", "Date & Time of Next Steps", "Inquiry Method", "Imported Inquiry Method",
             "Source Reported on Family Info Form", "Primary Contact Address", "Primary Contact Address 2",
             "Primary Contact City", "Primary Contact State", "Primary Contact Zip Code", "Primary Contact Country",
             "Secondary Contact Address", "Secondary Contact Address 2", "Secondary Contact City",
             "Secondary Contact State", "Secondary Contact Zip", "Secondary Contact Country",
             "Web Inquiry - Student Name", "Web Inquiry - Grade levels", "Web Inquiry - School",
             "All Decision Makers Present?", "Checked Student's Grades?", "Student Present?",
             "Planned Packages to Recommend", "Packages or MTM Schedule Recommended at Meeting", "Highest Package Value",
             "Highest Planned Hours to Recommend", "Highest Value of Packages Recommended", "Highest Hours Recommended",
             "Lowest Hours Recommended:", "Hours Purchased", "Purchased Package Value", "Recommended Frequency",
             "Finalized Frequency", "YTS Denial?", "Extra Incentive Offered?", "What was the extra incentive offered?",
             "Did that incentive lead to a closed sale?", "Package Purchased", "Reason Did Not Proceed",
             "Reason Did Not Proceed Details", "Price Quoted Assessment", "Price Quoted Tuition", "Recommended Next Steps",
             "Meeting Lead:", "Preferred Start Date"]


def older_pipeline_lines(P):
    out = []
    for col in C9_SINGLE:
        used = next((p for p in P if v(p, col)), None)
        if used is None:
            continue
        for p in P:
            if p is not used and v(p, col) and v(p, col).lower() != v(used, col).lower():
                out.append((f"Older pipeline {v(p, 'ID')} \u2013 {col}", v(p, col)))
    return out


def build_leads(ctx, kind, obj):
    """kind 'family' → obj = Family; kind 'orphan' → obj = Orphan (C19)."""
    from core.families import Family
    rel = "Leads_Pipeline/model.py"
    if kind == "family":
        fam, key, name = obj, obj.contact_id, None
    else:   # orphan: its pipeline / student fill the item exactly like a family's (C19), no Contacts row
        fam = Family(None, {}, [obj.row] if obj.file == "Pipelines" else [], [obj.row] if obj.file == "Students" else [])
        key, name = f"{obj.file}:{obj.record_id}", obj.item_name
    c, P, S = fam.contact, fam.pipelines, fam.students
    st = Staged("Leads Pipeline", key, name or "")
    if kind == "family":                                                                 # B1 #1
        st.name = first(v(c, "Name"), f"{v(c, 'First Name')} {v(c, 'Last Name')}".strip())
        if not st.name and S:
            st.name = "Parent of " + f"{v(S[0], 'First Name')} {v(S[0], 'Last Name')}".strip()
        if not st.name:      # B1 #1 gives nothing (no name, no student) and Monday refuses an empty name. C25: never
            st.name = f"Contact {key}"   # skip the item → fallback like B1b 'Student <ID>' (TEST case 9, 10 Dec)
            ctx.log("7", "Contacts", key, "INVALID_FORMAT", "B1 #1: no Name / First / Last Name and no student → "
                    f"item name fallback '{st.name}' (ask Bilal)", field="Item Name (Guardian Name)", value="")
        res = stage_map.stage_for_family(fam)
    else:
        res = stage_map.stage_for_orphan()
    st.group = res.stage
    V = st.values
    V["Account ID"] = ctx.account[key]                                                   # #2 (C14)
    V["Enrolled Students"] = str(sum(1 for s in S if v(s, "Student Status") == "Current Student"))  # #4
    if V["Enrolled Students"] == "0":
        V["Enrolled Students"] = None if kind == "orphan" else "0"
    V["Stage"] = res.stage                                                               # #5 (C17)
    types = []                                                                           # #6
    for s in S:
        for col in ("Assessment 1 Type", "Assessment 2 Type"):
            t = v(s, col)
            lab = "Assessment" if (t.lower() == "full" or t.lower().startswith("partial")) else EVAL_TYPE.get(t.lower())
            if t and not lab:
                st.rule_lines.append((col, t))
                ctx.log("7", st.board, key, "UNKNOWN_VALUE", "Evaluation Type: not a label", field=col, value=t)
            if lab and lab not in types:
                types.append(lab)
    V["Evaluation Type"] = types
    for col_m, field_ in (("Lead Temperature", "Lead Stage"), ("Engagement Status", "Lead Status")):  # #7, #8
        cv, pv = v(c, field_), c9(P, field_)
        val = cv or pv
        if cv and pv and cv != pv:
            src_p = next(p for p in P if v(p, field_))
            dc, dp = rules.to_date(v(c, "Date Modified")), rules.to_date(v(src_p, "Date Modified"))
            val = pv if (dp and (not dc or dp > dc)) else cv
            ctx.log("7", "Contacts", key, "CONFLICT", f"{col_m}: Contacts '{cv}' vs Pipelines '{pv}' → later Date Modified",
                    field=col_m, value=val)
        V[col_m] = label(ctx, st, rel, col_m, val, field_)
    owners = []                                                                          # #9, #10
    for p in P:
        if v(p, "Owner") and v(p, "Owner") not in owners:
            owners.append(v(p, "Owner"))
    V["Director"] = None                                                                 # People: empty in TEST (C13)
    V["Director (Legacy)"] = ", ".join(owners) if P else None
    rtm = []
    for p in P:                                                                          # #11, #12
        if v(p, "Responsible Team Member") and v(p, "Responsible Team Member") not in rtm:
            rtm.append(v(p, "Responsible Team Member"))
    V["Inquiry Owner"] = None
    V["Inquiry Owner (Legacy)"] = ", ".join(rtm) or None
    inits = []                                                                           # #13
    raw = [v(c, "Your Initials")] + [v(p, "Form Fill Initials") for p in P] + [v(s, "Form Fill Initials") for s in S]
    for r in raw:
        if not r or r.upper() in SKIP_INITIALS:
            continue
        for part in re.split(r"[/,]", r.upper()):
            part = part.strip()
            if not part or part in SKIP_INITIALS:
                continue
            want = part if part in CURRENT_INITIALS else f"{part} (former)"
            lab = label(ctx, st, rel, "Form Fill Initials", want, "Form Fill Initials")
            if lab and lab not in inits:
                inits.append(lab)
    V["Form Fill Initials"] = inits
    nsd = rules.to_date(c9(P, "Date & Time of Next Steps"))                             # #15
    if not nsd:
        ds = [d for d in (rules.to_date(v(s, "PL: Date & Time of Next Steps")) for s in S) if d]
        nsd = min(ds) if ds else None
    V["Next Touch Date"] = nsd                                                           # rev 9 name
    V["Lead Created Date"] = ctx.lead_created[key]                                       # #16
    V["Inquiry Date"] = ids.inquiry_date(P)                                              # #17
    V["Evaluation Date(s)"] = stage_map.evaluation_date(S)                               # #18
    gp = sorted({d for d in (rules.to_date(v(s, "Game Plan Meeting")) for s in S) if d})  # #19
    if len(gp) > 1:
        ctx.log("7", "Students", key, "CONFLICT", "Results Mtg Date: siblings differ → earliest", value=", ".join(map(str, gp)))
    V["Results Mtg Date"] = gp[0] if gp else None
    dur = first(*[first(v(s, "Game Plan Meeting Duration"), v(s, "Game Plan Meeting Duration (text)")) for s in S])  # #20
    dur = "90 minutes" if dur == "60-90 minutes" else dur
    V["Results Mtg Duration"] = label(ctx, st, rel, "Results Mtg Duration", dur, "Game Plan Meeting Duration")
    won = [d for d in (rules.to_date(v(p, "Date & Time Completed")) for p in P if v(p, "Pipeline Status") == "Closed - Won") if d]
    if won:                                                                              # #21
        V["Enrolled Date (Family)"] = min(won)
    else:
        en = [d for d in (rules.to_date(v(s, "Enrolled")) for s in S) if d]
        V["Enrolled Date (Family)"] = min(en) if en else None
    V["Dead Date"] = LB.dead_date(fam)[0]                                                # #22
    V["Aged Date"] = res.aged_date                                                       # #23
    lt = [d for d in [rules.to_date(v(c, "Last Activity"))] + [rules.to_date(v(p, "Last Activity")) for p in P]
          + [rules.to_date(v(s, "Last Activity")) for s in S] if d]
    V["Last Touch Date"] = max(lt) if lt else None                                       # #24
    im = v(c, "Inquiry Method") or first(c9(P, "Inquiry Method"), c9(P, "Imported Inquiry Method"),  # #28
                                         *[v(s, "Inquiry Method") for s in S], *[v(s, "(OLD) Inquiry Method") for s in S])
    im = {"web lead": "Web inquiry form", "phone call": "Call", "walk-in": "Walk-in"}.get(im.lower(), im)
    V["Inquiry Method"] = label(ctx, st, rel, "Inquiry Method", im, "Inquiry Method")
    src = in_order(ctx, fam, rel, "Source - How did you first hear about us?", log_conflict=False)   # #29
    V["Source - How did you first hear about us?"] = [x for x in [label(ctx, st, rel, "Source - How did you first hear about us?", src, "How did you first hear about us?")] if x]
    for col_m in ("Source - Other Detail", "Source Details", "Referred By"):             # #30–#32
        V[col_m] = in_order(ctx, fam, rel, col_m, log_conflict=False) or None
    ff = first(v(c, "Form Field: Source Reported on Family Info Form"), v(c, "Source Reported on Family Info Form"),  # #33
               c9(P, "Source Reported on Family Info Form"), *[v(s, "Primary Contact Source Reported on Family Info Form") for s in S])
    ff = "Online-Google" if ff == "Google" else ff
    V["Source (Family Form)"] = [x for x in [label(ctx, st, rel, "Source (Family Form)", ff, "Source Reported on Family Info Form")] if x]
    V["Primary Role"] = label(ctx, st, rel, "Primary Role", in_order(ctx, fam, rel, "Primary Role"), "Guardian Role")        # #34
    V["Primary Gender"] = label(ctx, st, rel, "Primary Gender", in_order(ctx, fam, rel, "Primary Gender"), "Gender")       # #35
    for col_m in ("Primary First Name", "Primary Last Name", "Primary Preferred Name / Phonetic"):                       # #36–#38
        V[col_m] = in_order(ctx, fam, rel, col_m) or None
    V["Primary Email"] = email_value(ctx, st, "Email", in_order(ctx, fam, rel, "Primary Email"))                                   # #39
    V["Primary Email Opt-In"] = label(ctx, st, rel, "Primary Email Opt-In", v(c, "Bulk Email Status"), "Bulk Email Status")  # #40
    V["Primary Email 2"] = email_value(ctx, st, "Email 2", v(c, "Email 2"))                                                          # #41
    V["Primary Mobile Phone"] = phone_value(ctx, st, "Primary Mobile Phone", in_order(ctx, fam, rel, "Primary Mobile Phone"))  # #43
    V["Primary SMS Opt-In"] = label(ctx, st, rel, "Primary SMS Opt-In", v(c, "Bulk SMS Status"), "Bulk SMS Status")      # #44
    V["Primary Home Phone"] = phone_value(ctx, st, "Primary Home Phone", in_order(ctx, fam, rel, "Primary Home Phone"))    # #45
    op = v(c, "Office Phone")                                                                                            # #46, #47
    m = re.search(r"(?:\bx|\bext\.?|\bextension)\s*(\d+)\s*$", op, re.I)
    split_ext = m.group(1) if m else ""
    V["Primary Work Phone"] = phone_value(ctx, st, "Primary Work Phone", op[:m.start()] if m else op)
    V["Primary Work Phone Ext"] = ", ".join(x for x in dict.fromkeys([v(c, "Office Phone Ext"), split_ext]) if x) or None
    V["Primary Employer"] = v(c, "Company") or None                                                                      # #48
    V["Primary Occupation"] = first(v(c, "Occupation"), v(c, "Title")) or None                                           # #49
    addr = ", ".join(x for x in [v(c, "Address"), v(c, "Address 2")] if x) if v(c, "Address") else \
        ", ".join(x for x in [c9(P, "Primary Contact Address"), c9(P, "Primary Contact Address 2")] if x)                # #50
    V["Primary Address"] = addr or None
    city = v(c, "City") or c9(P, "Primary Contact City")                                                                 # #51
    V["Primary City"] = city_fix(city) or None
    state = v(c, "State") or c9(P, "Primary Contact State")                                                              # #52
    V["Primary State"] = label(ctx, st, rel, "Primary State", state_label(state, city), "State")
    zipc = v(c, "Zip Code") or c9(P, "Primary Contact Zip Code")                                                         # #53
    V["Primary Zipcode"] = rules.zipcode(zipc) or None
    ctry = country_label(v(c, "Country") or c9(P, "Primary Contact Country"), state, zipc, addr)                         # #54
    V["Primary Country"] = [x for x in [label(ctx, st, rel, "Primary Country", ctry, "Country")] if x]
    V["Primary Birthday"] = date_value(ctx, st, "Birthday", v(c, "Birthday"))                                                               # #55
    V["Wedding Anniversary"] = date_value(ctx, st, "Wedding Anniversary", v(c, "Wedding Anniversary"))                                                 # #56
    V["Secondary Role"] = label(ctx, st, rel, "Secondary Role", in_order(ctx, fam, rel, "Secondary Role"), "Guardian Role (2)")      # #57
    V["Secondary Gender"] = label(ctx, st, rel, "Secondary Gender", in_order(ctx, fam, rel, "Secondary Gender"), "Gender (2)")      # #58
    for col_m in ("Secondary First Name", "Secondary Last Name", "Secondary Preferred Name / Phonetic"):                 # #59–#61
        V[col_m] = in_order(ctx, fam, rel, col_m) or None
    V["Secondary Email"] = email_value(ctx, st, "Email (2)", in_order(ctx, fam, rel, "Secondary Email"))                               # #62
    eo2 = v(c, "Bulk Email Status (2)")                                                                                  # #63 (rev 9)
    eo2 = {"single opt-in": "Single Opt-in", "transactional only": "Transactional and personal only"}.get(eo2.lower(), eo2)
    V["Secondary Email Opt-In"] = label(ctx, st, rel, "Secondary Email Opt-In", eo2, "Bulk Email Status (2)")
    V["Secondary Email 2"] = email_value(ctx, st, "Email 2 (2)", v(c, "Email 2 (2)"))                                                    # #64
    V["Secondary Mobile Phone"] = phone_value(ctx, st, "Secondary Mobile Phone", in_order(ctx, fam, rel, "Secondary Mobile Phone"))  # #65
    V["Secondary Home Phone"] = phone_value(ctx, st, "Secondary Home Phone", in_order(ctx, fam, rel, "Secondary Home Phone"))      # #66
    V["Secondary Work Phone"] = phone_value(ctx, st, "Secondary Work Phone", v(c, "Office Phone (2)"))                  # #67
    V["Secondary Work Phone Ext"] = v(c, "Office Phone Ext (2)") or None                                                 # #68
    V["Secondary Employer"] = v(c, "Company (2)") or None                                                                # #69
    V["Secondary Occupation"] = v(c, "Occupation (2)") or None                                                           # #70
    V["Secondary Address Same as Primary"] = rules.is_yes(v(c, "Address Same As Primary Contact")) or \
        any(rules.is_yes(v(p, "Secondary Contact Address Same As Primary Contact")) for p in P)                          # #71
    addr2 = ", ".join(x for x in [v(c, "Address (2)"), v(c, "Address 2 (2)")] if x) if v(c, "Address (2)") else \
        ", ".join(x for x in [c9(P, "Secondary Contact Address"), c9(P, "Secondary Contact Address 2")] if x)            # #72
    V["Secondary Address"] = addr2 or None
    city2 = v(c, "City (2)") or c9(P, "Secondary Contact City")                                                          # #73
    V["Secondary City"] = city_fix(city2) or None
    state2 = v(c, "State (2)") or c9(P, "Secondary Contact State")                                                       # #74
    V["Secondary State"] = label(ctx, st, rel, "Secondary State", state_label(state2, city2), "State (2)")
    zip2 = v(c, "Zip Code (2)") or c9(P, "Secondary Contact Zip")                                                        # #75
    V["Secondary Zipcode"] = rules.zipcode(zip2) or None
    ctry2 = country_label(v(c, "Country (2)") or c9(P, "Secondary Contact Country"), state2, zip2, addr2)                # #76
    V["Secondary Country"] = [x for x in [label(ctx, st, rel, "Secondary Country", ctry2, "Country (2)")] if x]
    V["Secondary Birthday"] = date_value(ctx, st, "Birthday (2)", v(c, "Birthday (2)"))                                                         # #77
    V["Secondary Contact Deceased"] = rules.is_yes(v(c, "Deceased (2)"))                                                 # #78
    V["Au Pair / Nanny Name"] = in_order(ctx, fam, rel, "Au Pair / Nanny Name") or None                                  # #79
    V["Au Pair / Nanny Email"] = email_value(ctx, st, "Au Pair / Nanny Email", in_order(ctx, fam, rel, "Au Pair / Nanny Email"))                   # #80
    V["Au Pair / Nanny Mobile Phone"] = phone_value(ctx, st, "Au Pair / Nanny Mobile Phone", in_order(ctx, fam, rel, "Au Pair / Nanny Mobile Phone"))  # #81
    V["Other Family Members / Additional Caregivers"] = other_family_members(c) or None                                 # #82
    for col_m in ("Emergency Contact Name", "Emergency Contact Relationship", "Emergency Contact Address", "Doctor"):   # #83, #84, #87, #88
        V[col_m] = in_order(ctx, fam, rel, col_m) or None
    V["Emergency Contact Phone"] = phone_value(ctx, st, "Emergency Contact Phone", in_order(ctx, fam, rel, "Emergency Contact Phone"))  # #85
    V["Emergency Contact Email"] = email_value(ctx, st, "Emergency Contact Email", in_order(ctx, fam, rel, "Emergency Contact Email"))             # #86
    V["Doctor's Phone"] = phone_value(ctx, st, "Doctor's Phone", in_order(ctx, fam, rel, "Doctor's Phone"))             # #89
    med = [f for _fl, f in sources(ctx, rel, "Medical Care Authorized")]                                                 # #90
    V["Medical Care Authorized"] = rules.is_yes(v(c, med[0])) or any(rules.is_yes(v(s, med[1])) for s in S)
    cost = [f for _fl, f in sources(ctx, rel, "Emergency Costs Accepted")]                                               # #91
    V["Emergency Costs Accepted"] = rules.is_yes(v(c, cost[0])) or any(rules.is_yes(v(s, cost[1])) for s in S)
    V["Emergency Release Signed Date"] = date_or_none(first(v(c, "Date emergency release signed"),                       # #92
                                                            *[v(s, "Family Emergency Contact Date Signed") for s in S]))
    V["Emergency Release Signed By"] = v(c, "Full Name of Parent / Guardian Submitting Form") or None                    # #93
    V["Weblead Student(s)"] = c9(P, "Web Inquiry - Student Name") or None                                                # #94
    V["Weblead Grade Level(s)"] = c9(P, "Web Inquiry - Grade levels") or None                                            # #95
    V["Weblead School(s)"] = c9(P, "Web Inquiry - School") or None                                                       # #96
    bt, _text = LB.best_time(fam)                                                                                        # #97
    V["Best Time to Call"] = bt
    notes_html = c9(P, "Web Inquiry - Student notes")                                                                    # #98
    V["Weblead Student Notes"] = html.unescape(re.sub(r"<[^>]+>", "", notes_html)).strip() or None
    for col_m, field_ in (("All Decision Makers Present?", "All Decision Makers Present?"),                              # #99, #102–#104
                          ("Checked Student's Grades?", "Checked Student's Grades?"), ("Student Present?", "Student Present?")):
        V[col_m] = label(ctx, st, rel, col_m, c9(P, field_), field_)
    rdm_field = sources(ctx, rel, "Reason Decision Maker(s) Missing")[0][1]
    V["Reason Decision Maker(s) Missing"] = [x for x in [label(ctx, st, rel, "Reason Decision Maker(s) Missing", c9(P, rdm_field), strip_q(rdm_field))] if x]
    for col_m, suffix in (("Meeting Attendees", ""), ("Missing Decision Makers", " (m)")):                               # #100, #101
        pick = next((p for p in P if any(rules.is_yes(v(p, a + suffix)) for a in ATTENDEES)), None)
        V[col_m] = [a for a in ATTENDEES if pick and rules.is_yes(v(pick, a + suffix))]
    V["Meeting Lead"] = None                                                                                             # #106 (TEST: People empty)
    V["Meeting Lead (Legacy)"] = c9(P, "Meeting Lead:") or None                                                          # #107
    V["Other Staff Attending"] = None                                                                                    # #108 (TEST: People empty)
    paras = []                                                                                                           # #109
    for _fl, f in sources(ctx, rel, "Meeting Notes"):
        ans = c9(P, f)
        if ans:
            paras.append(question_answer(f, ans))
    V["Meeting Notes"] = "\n\n".join(paras) or None
    for col_m, field_ in (("Planned Packages", "Planned Packages to Recommend"),                                         # #110, #113
                          ("Packages Recommended", "Packages or MTM Schedule Recommended at Meeting")):
        V[col_m] = labels_multi(ctx, st, rel, col_m, rules.split_multi(c9(P, field_)), field_)
    for col_m, field_ in (("Highest Package Value", "Highest Package Value"), ("Highest Planned Hours", "Highest Planned Hours to Recommend"),  # #111, #112, #114–#116, #121
                          ("Highest Value Recommended", "Highest Value of Packages Recommended"),
                          ("Highest Hours Recommended", "Highest Hours Recommended"),
                          ("Lowest Hours Recommended", "Lowest Hours Recommended:"), ("Hours Purchased", "Hours Purchased")):
        V[col_m] = num(c9(P, field_))
    V["Purchased Package Value"] = num(c9(P, "Purchased Package Value"), zero=("0", "0.01"))                             # #120
    if V["Purchased Package Value"] in ("0.01",):
        V["Purchased Package Value"] = None
    V["Recommendation Change Reason"] = c9(P, sources(ctx, rel, "Recommendation Change Reason")[0][1]) or None          # #117
    for col_m, field_ in (("Recommended Frequency", "Recommended Frequency"), ("Finalized Frequency", "Finalized Frequency"),  # #118, #122–#126
                          ("Financing Lender Denial", "YTS Denial?"), ("Incentive Offered?", "Extra Incentive Offered?"),
                          ("Incentive Type", "What was the extra incentive offered?"),
                          ("Incentive Closed Sale?", "Did that incentive lead to a closed sale?")):
        V[col_m] = label(ctx, st, rel, col_m, c9(P, field_), field_)
    ppu, pag = c9(P, "Package Purchased"), c9(P, "Package Agreed (old)")                                                 # #119 (rev 9)
    pp = financed(first(ppu, pag))
    V["Package Purchased"] = [x for x in [label(ctx, st, rel, "Package Purchased", pp, "Package Purchased")] if x]
    package_agreed_line = pag if (ppu and pag and financed(ppu).lower() != financed(pag).lower()) else None   # tab 7 line 18
    paras = [question_answer(f, c9(P, f)) for _fl, f in sources(ctx, rel, "Incentive Notes") if c9(P, f)]             # #127
    V["Incentive Notes"] = "\n\n".join(paras) or None
    V["Reason Did Not Proceed"] = labels_multi(ctx, st, rel, "Reason Did Not Proceed",                                  # #128
                                               [rdnp_wording(x) for x in rules.split_multi(c9(P, "Reason Did Not Proceed"))],
                                               "Reason Did Not Proceed")
    V["Sales Notes"] = c9(P, "Reason Did Not Proceed Details") or None                                                   # #129
    V["Evaluation Price Quoted"] = first(*[v(s, "PL: Price Quoted Assessment") for s in S], c9(P, "Price Quoted Assessment")) or None  # #130
    V["Tuition Price Quoted"] = first(*[v(s, "PL: Price Quoted Tuition") for s in S], c9(P, "Price Quoted Tuition")) or None  # #131
    V["Recommended Next Steps"] = first(*[v(s, "PL: Recommended Next Steps") for s in S], c9(P, "Recommended Next Steps")) or None  # #132
    tags = []                                                                                                            # #134
    for p in P:
        tags += rules.split_multi(v(p, "Pipeline Tags"))
    V["Pipeline Tags"] = labels_multi(ctx, st, rel, "Pipeline Tags", tags, "Pipeline Tags")
    has_fd = any(v(s, "Student Status") in ENROLLED for s in S)
    older = older_pipeline_lines(P)                                                                     # tab 7 line 19 (C9)
    if kind == "family":
        legacy = LB.leads_lines(fam, has_fd, older, package_agreed_line)                                # #136 (tab 7)
    else:
        legacy = LB.leads_lines(fam, False, older, package_agreed_line) if fam.pipelines else []
    for file, rows in (("Contacts", [c] if c else []), ("Pipelines", P)):                                # check 20
        for r in rows:
            for col, val in LB.not_migrated_lines(file, r):
                st.rule_lines.append((col, val))
                ctx.log("7", file, v(r, "ID") or key, "UNKNOWN_VALUE", "tab 7 NOT MIGRATED column has a value",
                        field=col, value=val)
    st.legacy_lines = legacy
    link = first(*[v(s, "Family Information & Emergency Release Form") for s in S])                                     # #137
    V["Guardian Info & Emergency Release Form (link) (Legacy)"] = (link, "Form link") if link else None
    pre = v(c, "SYS | Unformatted Prefill Link")                                                                         # #138
    V["Family Info Form (Prefill) (Legacy)"] = (pre, "Form link") if pre else None
    V["Legacy Contact ID"] = fam.contact_id                                                                              # #139
    V["Legacy Unique ID"] = v(c, "Unique ID") or None                                                                    # #140
    V["Legacy Pipeline ID(s)"] = ", ".join(v(p, "ID") for p in P) or None                                                # #141
    nums = []                                                                                                            # #142
    as_num = legacy_num
    for s in S:
        mcl, ln = as_num(v(s, "MCL Lead Number")), as_num(v(s, "Lead Number"))
        val = mcl or ln
        if mcl and ln and mcl != ln:
            try:
                val = min(mcl, ln, key=lambda x: float(x))
            except ValueError:
                val = mcl
            ctx.log("7", "Students", v(s, "ID"), "CONFLICT", "Legacy Lead #: MCL Lead Number ≠ Lead Number → smaller",
                    field="Legacy Lead #", value=ln if val == mcl else mcl)
        if val and val not in nums:
            nums.append(val)
    V["Legacy Lead #"] = ", ".join(nums) or None
    pros = list(dict.fromkeys(legacy_num(v(s, "Prospect Number")) for s in S if legacy_num(v(s, "Prospect Number"))))  # #143
    V["Legacy Prospect #"] = ", ".join(pros) or None
    st.updates += []          # family Updates are built by the loader (C16) — see build_family_updates
    finish_long_texts(ctx, st, rel)
    return st


# ── B1b SUBITEM (every student) ─────────────────────────────────────────────
DESIRED = ["This Week", "Next Week", "Within 7-14 Days", "Within 30 Days", "Summer", "Fall", "Winter", "Spring", "Unsure"]


def school_value(ctx, st, rel, column, s):
    """B1b #4 / B2 #22 (rev 9): 'School Name' → same-text label or the tab 11 Part A1b old-name map; 'Other' →
    'School - Other' matched to one label (name, name before brackets, names inside them, old names) else 'Other'.
    Neither → blank + Legacy Note + UNKNOWN_VALUE (C12)."""
    lab, unknown = option_lists.school_label(v(s, "School Name"), v(s, "School - Other"))
    if unknown:
        st.rule_lines.append(("School Name", unknown))
        ctx.log("7", st.board, st.key, "UNKNOWN_VALUE", f"{column}: not a label" + schema.hint(column, unknown),
                field=column, value=unknown)
        return []
    if lab and lab not in ctx.label_list(rel, column):       # board built from the same tab 11 list → never expected
        return [x for x in [label(ctx, st, rel, column, lab, "School Name")] if x]
    return [lab] if lab else []


def grade_value(ctx, st, rel, column, s):
    g = v(s, "Grade Level")
    return label(ctx, st, rel, column, g, "Grade Level")


def build_subitem(ctx, s, pipelines, contact=None, log=True):
    rel = "Leads_Pipeline/model_subitems.py"
    st = Staged("Leads Pipeline — Subitems", v(s, "ID"),
                first(f"{v(s, 'First Name')} {v(s, 'Last Name')}".strip(), f"Student {v(s, 'ID')}"))   # #1
    V = st.values
    fam_like = type("F", (), {"pipelines": pipelines, "contact": contact})()                             # #2 (C23, rev 9)
    ps, pst = stage_map.family_pipeline_stage(fam_like)
    stage, row, fallback = stage_map.student_stage(v(s, "Student Status"), ps, pst)
    V["Student Stage"] = stage
    if row == 14 and v(s, "Student Status"):
        st.rule_lines.append(("Student Status", v(s, "Student Status")))
    if fallback and log:
        ctx.log("7", "Students", st.key, "STAGE_FALLBACK",
                f"C23 row {row}: Student Status '{v(s, 'Student Status')}', Pipeline Stage '{ps}', Pipeline Status '{pst}'",
                field="Student Stage", value=stage)
    V["Grade Level"] = grade_value(ctx, st, rel, "Grade Level", s)                                       # #3
    V["School"] = school_value(ctx, st, rel, "School", s)                                                 # #4
    nf = first(v(s, "PL: Are new forms needed?"), c9(pipelines, "Are new forms needed?"))                 # #6
    nfl = nf.lower()
    nfm = "Yes" if nfl in ("y", "yes") else "No" if nfl == "no" else \
        "Student info form only" if nfl in ("yes - student info only", "no, only new student info form") else nf
    V["New Forms Needed"] = label(ctx, st, rel, "New Forms Needed", nfm, "Are new forms needed?")
    V["Student Concerns / Needs"] = v(s, "PL: Student Concerns / Needs") or None                          # #7
    V["Subjects Needed"] = v(s, "Subjects Needed") or None                                                # #8
    V["Potential Recommendations"] = first(v(s, "PL: Potential Tutoring Recommendations"),                # #9
                                           c9(pipelines, "Potential Tutoring Recommendations")) or None
    ds = rules.split_multi(v(s, "Desired Start Automation - Do Not Touch"), sep=";")                      # #10
    if not ds:
        ds = [d for d in DESIRED if rules.is_yes(v(s, d))]
    if not ds and v(s, "When do they want to start"):
        ds = rules.split_multi(v(s, "When do they want to start"))
    ds = ["Within 30 Days" if d.strip().lower() == "within month" else d for d in ds]   # rev 9: older wording
    V["Desired Start"] = labels_multi(ctx, st, rel, "Desired Start", ds, "Desired Start")
    loc = first(v(s, "Preferred Class Location"), v(s, "Preferred Class Location (OLD)"))                 # #11
    locm = {"in-person": "In-Person", "online": "Online", "in-person,online": "Both"}.get(loc.lower().replace(" ", ""), loc)
    V["Preferred Location"] = label(ctx, st, rel, "Preferred Location", locm, "Preferred Class Location")
    for n in (1, 2):                                                                                      # #12–#17
        V[f"Evaluation {n} Type"] = label(ctx, st, rel, f"Evaluation {n} Type", v(s, f"Assessment {n} Type"), f"Assessment {n} Type")
        V[f"Evaluation {n} Date"] = rules.to_date(first(v(s, f"Assessment {n}"), v(s, f"Assessment {n} old")))
        V[f"Evaluation {n} Duration"] = label(ctx, st, rel, f"Evaluation {n} Duration",
                                             first(v(s, f"Assessment {n} Duration"), v(s, f"Assessment {n} Duration (text)")),
                                             f"Assessment {n} Duration")
    st.legacy_lines = LB.subitem_lines(s)                                                                 # #20 line 1
    finish_long_texts(ctx, st, rel)
    return st


# ── B2 STUDENT DATABASE (ever-enrolled students; also used for C20 lines) ───
def yes_explain(a, b):
    """B2 #52–#57: '1a' = Yes → the explanation, or 'Yes'; not Yes but an explanation → it (skip bare No); else blank."""
    if rules.is_yes(a):
        return b or "Yes"
    if b and b.strip().lower() != "no":
        return b
    return None


def build_student_db(ctx, s, contact):
    rel = "Student_Database/model.py"
    st = Staged("Student Database", v(s, "ID"), f"{v(s, 'First Name')} {v(s, 'Last Name')}".strip())    # #1
    V = st.values
    status = {"Current Student": "Active", "Past Student": "Inactive", "Graduate": "Graduate"}.get(v(s, "Student Status"))
    st.group = status
    V["First Name"] = v(s, "First Name") or None                                                          # #2
    V["Last Name"] = v(s, "Last Name") or None                                                            # #3
    V["Student ID"] = ctx.student_id.get(v(s, "ID"))                                                      # #4 (C14)
    V["Status"] = status                                                                                  # #6
    V["Preferred Name / Phonetic"] = v(s, "Preferred Name / Phonetic") or None                   # #7
    V["Grade Level"] = grade_value(ctx, st, rel, "Grade Level", s)                                       # #8
    V["Graduation Year"] = date_value(ctx, st, "Graduation Year (Please select June 1)", v(s, "Graduation Year (Please select June 1)"))                  # #9
    V["Birthday"] = date_value(ctx, st, "DOB", v(s, "DOB"))                                                            # #10
    V["Pronouns"] = LB.pronouns(v(s, "Pronouns"))[0]                                                      # #12 (rev 9; Other → tab 7 line 12)
    V["Gender"] = label(ctx, st, rel, "Gender", v(s, "Gender"), "Gender")                                 # #13
    V["Student Email"] = email_value(ctx, st, "Email", v(s, "Email"))                                               # #14
    V["Student Email Opt-In"] = label(ctx, st, rel, "Student Email Opt-In", v(s, "Bulk Email Status"), "Bulk Email Status")  # #15
    V["Student Phone"] = phone_value(ctx, st, "Student Phone", v(s, "SMS Number"))                        # #16
    V["Student SMS Opt-In"] = label(ctx, st, rel, "Student SMS Opt-In", v(s, "Bulk SMS Status"), "Bulk SMS Status")  # #17
    V["Watchlist"] = "Yes" if (rules.is_yes(v(s, "Priority Student")) or v(s, "High Priority").upper() == "Y") else None  # #19
    V["School"] = school_value(ctx, st, rel, "School", s)                                                 # #22
    V["School - Other"] = v(s, "School - Other") or None                                                  # #23
    sd = label(ctx, st, rel, "School District", v(s, "School District"), "School District")               # #24
    if not sd:                       # rev 9: still blank → district of the School label (tab 11 Part A1 col 5);
        sch = (V["School"] or [""])[0]   # never replaces a district that came from Ontraport
        sd = rules.match_label(option_lists.district_for_school(sch), ctx.label_list(rel, "School District")) or None
    V["School District"] = [sd] if sd else []
    V["Teacher Name"] = v(s, "Teacher Name") or None                                                      # #25
    V["Principal Name"] = v(s, "Principal Name") or None                                                  # #26
    V["School Phone"] = phone_value(ctx, st, "School Phone", v(s, "School Phone"))                        # #27
    sp_f = sources(ctx, rel, "Special Placement")[0][1]
    V["Special Placement"] = label(ctx, st, rel, "Special Placement", v(s, sp_f), sp_f)                   # #28
    det = v(s, "10b. Description of placement")                                                           # #29
    V["Special Placement Details"] = None if det.lower() == "no" else (det or None)
    V["IEP / 504"] = label(ctx, st, rel, "IEP / 504", v(s, "IEP or 504 Plan?"), "IEP or 504 Plan?")       # #30
    V["IEP / 504 Accommodations"] = v(s, "IEP / 504 Accommodations") or None                              # #31
    V["Extra Time Details"] = v(s, sources(ctx, rel, "Extra Time Details")[0][1]) or None                 # #32
    for col_m in ("Academic Goal Level", "Self-Motivation", "Attitude Towards School"):                   # #33, #35, #37
        f = sources(ctx, rel, col_m)[0][1]
        V[col_m] = label(ctx, st, rel, col_m, v(s, f), f)
    for col_m in ("Needs Improvement", "School Concerns"):                                                # #34, #38
        f = sources(ctx, rel, col_m)[0][1]
        V[col_m] = labels_multi(ctx, st, rel, col_m, rules.split_multi(v(s, f)), f)
    V["Family Goals for Student"] = v(s, "Family goals") or None                                          # #36
    osi_f = sources(ctx, rel, "Organizational Session Interest")[0][1]                                    # #39
    osi = v(s, osi_f)
    osim = "Yes" if osi.lower().startswith("yes") else "No" if osi.lower().startswith("no") else osi
    V["Organizational Session Interest"] = label(ctx, st, rel, "Organizational Session Interest", osim, osi_f)
    V["Learner Type"] = labels_multi(ctx, st, rel, "Learner Type",                                        # #40
                                     [x.strip() for x in v(s, "9. Type of learner").split(",") if x.strip()], "9. Type of learner")
    V["Estimated Hours to Goal"] = v(s, "Total Hours to Goal") or None                                    # #41
    V["Goal Level / Target Score"] = v(s, "Goal Level / Score (to reach)") or None                        # #42
    V["Current Program"] = v(s, "Current Program") or None                                                # #43
    for col_m in ("Vision / Speech / Hearing Issue", "Glasses in Tutoring", "Allergies",                  # #52–#57
                  "Early Childhood Health Issues", "Current Health Issues", "Medication"):
        (_f1, a), (_f2, b) = sources(ctx, rel, col_m)[:2]
        V[col_m] = yes_explain(v(s, a), v(s, b))
    V["Had Psych / Neuro Evaluation"] = label(ctx, st, rel, "Had Psych / Neuro Evaluation",               # #58
                                              v(s, sources(ctx, rel, "Had Psych / Neuro Evaluation")[0][1]), "7a")
    V["Evaluation When"] = v(s, "7b. When") or None                                                       # #59
    V["Evaluation By"] = v(s, "7c. By whom?") or None                                                     # #60
    V["Evaluation Reason"] = v(s, sources(ctx, rel, "Evaluation Reason")[0][1]) or None                   # #61
    ld_f = sources(ctx, rel, "Learning Differences")[0][1]                                                # #62
    V["Learning Differences"] = labels_multi(ctx, st, rel, "Learning Differences", rules.split_multi(v(s, ld_f)), strip_q(ld_f))
    V["Learning Differences - Other"] = v(s, "8b. Other") or None                                         # #63
    V["Anxiety"] = label(ctx, st, rel, "Anxiety", v(s, "Student Has Anxiety?"), "Student Has Anxiety?")   # #64
    V["Depression"] = label(ctx, st, rel, "Depression", v(s, "Student Has Depression?"), "Student Has Depression?")  # #65
    ph = [f for _fl, f in sources(ctx, rel, "Photo Permission")[:3]]                                      # #66
    with_name, without, dont = (rules.is_yes(v(s, h)) for h in ph)
    st.photo_all_three = with_name and without and dont
    if dont:
        V["Photo Permission"] = "Don't use photo"
    elif with_name and without:
        V["Photo Permission"] = "Photo without name"
    elif with_name:
        V["Photo Permission"] = "Photo with name"
    elif without:
        V["Photo Permission"] = "Photo without name"
    else:
        ic = first(v(s, "Image Consent"), v(s, "Family Image Consent"), v(contact, "Image Consent") if contact else "")
        V["Photo Permission"] = label(ctx, st, rel, "Photo Permission", ic, "Image Consent")
    V["Enrolled Date"] = date_value(ctx, st, "Enrolled", v(s, "Enrolled"))                                                  # #67
    ends = [d for d in [rules.to_date(v(s, "Last Day"))] + [rules.to_date(v(s, f"End Date {n}")) for n in range(2, 8)] if d]
    V["Most Recent Last Day"] = max(ends) if ends else None                                               # #68
    periods = {1: rules.split_multi(v(s, "Reason Left"))}                                                 # #74 / #88–#93
    for n in range(2, 8):
        periods[n] = rules.split_multi(v(s, f"Reason Left {n}"))
    have = {r for p in periods.values() for r in p}
    extra = [r for r in rules.split_multi(v(s, "Reason Student Left")) if r not in have]
    if extra:
        target = max([n for n in periods if periods[n]] or [1])
        periods[target] += extra
    V["Reason Left 1"] = labels_multi(ctx, st, rel, "Reason Left 1", periods[1], "Reason Left")
    for n in range(2, 8):
        V[f"Reason Left {n}"] = labels_multi(ctx, st, rel, f"Reason Left {n}", periods[n], f"Reason Left {n}")
    latest = next((n for n in range(7, 0, -1) if periods[n]), None)                                       # #69
    V["Most Recent Reason Left"] = labels_multi(ctx, Staged("x", "x", ""), rel, "Most Recent Reason Left",
                                                periods[latest], "Reason Left") if latest else []
    V["Start Date 1"] = date_value(ctx, st, "First Day", v(s, "First Day"))                                                  # #72
    V["End Date 1"] = date_value(ctx, st, "Last Day", v(s, "Last Day"))                                                     # #73
    V["Reason Left Notes"] = v(s, "More Information") or None                                             # #75
    for n in range(2, 8):                                                                                 # #76–#87
        V[f"Start Date {n}"] = date_value(ctx, st, f"Start Date {n}", v(s, f"Start Date {n}"))
        V[f"End Date {n}"] = date_value(ctx, st, f"End Date {n}", v(s, f"End Date {n}"))
    V["Upcoming SAT Date"] = date_value(ctx, st, "Current SAT Test Date", v(s, "Current SAT Test Date"))                                 # #94
    V["Upcoming ACT Date"] = date_value(ctx, st, "Current ACT Test Date", v(s, "Current ACT Test Date"))                                 # #95
    V["Upcoming PSAT Date"] = date_value(ctx, st, "Current PSAT Test Date", v(s, "Current PSAT Test Date"))                               # #96
    V["Notes"] = v(s, "Notes") or None                                                                    # #125 (C22 below)
    l1 = first(v(s, "Student Information Form"), v(s, "SYS | Unformatted Student Info"))                  # #128
    V["Student Info Form (link) (Legacy)"] = (l1, "Form link") if l1 else None
    l2 = first(v(s, "Enrollment Consents & Acknowledgements"), v(s, "SYS | Unformatted Prefill URL"))     # #129
    V["Enrollment Consents Form (link) (Legacy)"] = (l2, "Form link") if l2 else None
    V["Legacy Student Record ID"] = v(s, "ID")                                                            # #130
    V["Legacy Unique ID"] = v(s, "Unique ID") or None                                                     # #131
    V["Legacy Student #"] = first(legacy_num(v(s, "ST.")), legacy_num(v(s, "Student Number"))) or None                            # #132
    V["Student Tags"] = labels_multi(ctx, st, rel, "Student Tags", rules.split_multi(v(s, "Student Tags")), "Student Tags")  # #133
    st.legacy_lines = LB.student_db_lines(s)                                                              # #127 (tab 7)
    for col, val in LB.not_migrated_lines("Students", s):                                                 # check 20
        st.rule_lines.append((col, val))
        ctx.log("7", "Students", v(s, "ID"), "UNKNOWN_VALUE", "tab 7 NOT MIGRATED column has a value", field=col, value=val)
    finish_long_texts(ctx, st, rel)
    return st


def c20_lines(ctx, sd_stage):
    """C20: never-enrolled student → '<Student Database column name>: <value>' for every value that belongs to a
    Student Database column (board order), + that column's C12 lines."""
    lines = []
    for c in ctx.models["Student_Database/model.py"].COLUMNS:
        name = c["name"]
        if name not in sd_stage.values or name in ("Status", "Student ID", "Legacy Note (Student)"):
            continue
        val = sd_stage.values[name]
        if val in (None, "", [], False):
            continue
        if isinstance(val, list):
            val = ", ".join(map(str, val))
        elif isinstance(val, tuple):
            val = val[0]
        elif val is True:
            val = "Yes"
        elif hasattr(val, "isoformat"):
            val = rules.mdy(val)                                    # rev 9: dates in notes as MM/DD/YYYY
        lines.append((name, val))
    return lines + list(sd_stage.legacy_lines) + list(sd_stage.rule_lines)


# ── B3 FAMILY DATABASE ──────────────────────────────────────────────────────
def build_family_db(ctx, fam, leads_stage):
    rel = "Family_Database/model.py"
    c, S = fam.contact, fam.students
    st = Staged("Family Database", fam.contact_id, leads_stage.name)                                    # #1 (same as Leads)
    status = "Active" if any(v(s, "Student Status") == "Current Student" for s in S) else "Inactive"    # #3
    st.group = status
    V = st.values
    V["Account ID"] = ctx.account[fam.contact_id]                                                       # #2
    V["Family Status"] = status
    cat = first(v(c, "ABC Family Category"), *[v(s, "ABC Family Category") for s in S])                 # #4
    V["Family Category"] = label(ctx, st, rel, "Family Category", cat, "ABC Family Category")
    V["Contact Tags"] = labels_multi(ctx, st, rel, "Contact Tags", rules.split_multi(v(c, "Contact Tags")), "Contact Tags")  # #5
    V["Director"] = None                                                                                # #6 (TEST: People empty)
    gr = first(v(c, "Review Solicitation Okay"), *[v(s, "Family Review Solicitation Okay") for s in S])  # #13
    V["Google Review OK?"] = label(ctx, st, rel, "Google Review OK?", gr, "Review Solicitation Okay")
    V["Review Given Date"] = rules.to_date(first(v(c, "Date of Review"), *[v(s, "Family Date of Review") for s in S]))  # #14
    st.legacy_lines = []
    return st


# ── B4 TEST SCORES ──────────────────────────────────────────────────────────
def test_columns(ctx):
    return [c for c in ctx.models["Test_Scores/model.py"].COLUMNS if c["how"] == "COPY" and c["monday_type"] != "name"]


def has_test_data(ctx, s):
    """B4 #1: ANY test value (a date, a score above 0, a percentile or a note) in any Pr./Ac. test column."""
    for c in test_columns(ctx):
        f = parse_sources(c["source"])[0][1]
        val = v(s, f)
        if not val:
            continue
        if c["monday_type"] == "numbers":
            if rules.number(val):
                return True
        else:
            return True
    return False


def latest_best(s, pairs):
    att = []
    for dcol, ccol in pairs:
        comp = rules.number(v(s, ccol))
        if comp:
            att.append((rules.to_date(v(s, dcol)), float(comp), comp))
    if not att:
        return None, None, None, None
    dated = [a for a in att if a[0]]
    latest = max(dated, key=lambda a: a[0]) if dated else None
    best = sorted(att, key=lambda a: (-a[1], a[0] or rules.to_date("12-31-9999")))[0]
    return (latest[2] if latest else None, latest[0] if latest else None, best[2], best[0])


def build_test_scores(ctx, s):
    rel = "Test_Scores/model.py"
    st = Staged("Test Scores", v(s, "ID"), f"{v(s, 'First Name')} {v(s, 'Last Name')}".strip())        # #1
    st.group = "Students"
    V = st.values
    pct_notes = []
    for c in test_columns(ctx):                                                                          # COPY columns
        f = parse_sources(c["source"])[0][1]
        val = v(s, f)
        if c["monday_type"] == "date":
            V[c["name"]] = date_value(ctx, st, f, val)
        elif c["monday_type"] == "numbers" and c["name"].startswith("Composite Percentile"):         # C24 (rev 9)
            V[c["name"]] = None
            if val:
                n, note, unknown = rules.percentile(val)
                V[c["name"]] = n
                if note:
                    pct_notes.append((c["name"].replace("Composite Percentile", "Notes", 1), note))
                if unknown:
                    ctx.log("7", "Students", v(s, "ID"), "UNKNOWN_VALUE", "C24: percentile has no number",
                            field=c["name"], value=val)
        elif c["monday_type"] == "numbers":
            V[c["name"]] = num(val)
        else:
            V[c["name"]] = val or None
    for notes_col, note in pct_notes:          # C24: after any existing note, separated by ' · '
        V[notes_col] = " · ".join(x for x in [V.get(notes_col), note] if x)
    for test, pairs in (("SAT", [(f"TEST DATE - Ac.SAT {n}", f"Composite Score - Ac.SAT {n}") for n in (1, 2, 3)]),   # #10–#21
                        ("ACT", [("TEST DATE -Ac.ACT 1", "Composite Score - Ac.ACT 1")] +
                         [(f"TEST DATE - Ac.ACT {n}", f"Composite Score - Ac.ACT {n}") for n in (2, 3)]),
                        ("PSAT", [(f"Test Date - Ac.PSAT {n}", f"Composite Score - Ac.PSAT {n}") for n in (1, 2)])):
        ls, ld, bs, bd = latest_best(s, pairs)
        V[f"Latest {test} Score"], V[f"Latest {test} Date"], V[f"Best {test} Score"], V[f"Best {test} Date"] = ls, ld, bs, bd
    finish_long_texts(ctx, st, rel)
    return st


# ── B5 COLLEGE PLANNING ─────────────────────────────────────────────────────
COLLEGE_FIELDS = (["Year Starting College (Please select August 31)", "College Offer Accepted", "Major or Field of Study",
                   "Enrolled in TC College Planning", "Imported College Bound Notes"]
                  + [f"College Application {n}" for n in range(1, 11)] + [f"Application Notes {n}" for n in range(1, 11)]
                  + [f"College {n}" for n in range(1, 6)] + [f"Scholarship {n}" for n in range(1, 6)]
                  + [f"Application {n}" for n in range(1, 11)])


def has_college_data(s):
    """B5 #1: ANY of the listed fields filled, Value 1–5 above 0."""
    return any(v(s, f) for f in COLLEGE_FIELDS) or any(rules.number(v(s, f"Value {n}")) for n in range(1, 6))


def build_college(ctx, s):
    rel = "College_Planning/model.py"
    st = Staged("College Planning", v(s, "ID"), f"{v(s, 'First Name')} {v(s, 'Last Name')}".strip())   # #1
    st.group = "Students"
    V = st.values
    for c in ctx.models[rel].COLUMNS:
        if c["how"] not in ("COPY", "MAP") or c["monday_type"] == "name":
            continue
        f = parse_sources(c["source"])[0][1] if c["source"] else ""
        val = v(s, f)
        if c["name"] == "Year Starting College":                                                         # #4
            V[c["name"]] = date_value(ctx, st, f, val)
        elif c["monday_type"] == "numbers":                                                              # Scholarship Value n
            V[c["name"]] = num(val)
        elif c["monday_type"] == "status":                                                               # #7
            V[c["name"]] = label(ctx, st, rel, c["name"], val, f)
        elif c["monday_type"] == "dropdown":                                                             # Admission Type n
            lab = label(ctx, st, rel, c["name"], val, f)
            V[c["name"]] = [lab] if lab else []
        else:
            V[c["name"]] = val or None
    finish_long_texts(ctx, st, rel)
    return st
