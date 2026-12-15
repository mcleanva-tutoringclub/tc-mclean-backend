"""Account IDs and Student IDs (guide C14) + the dates they are ordered by.

C14  Account ID: 'A-' + 6 digits (A-000001 …), one per Leads item, ordered by the Leads column
     'Lead Created Date' (B1 #16; oldest first; same date → lower Contacts 'Contact ID' first;
     'Family unknown' items have no Contact ID → after the others with the same date, lower
     Pipelines/Students 'ID' first).
     Student ID: 'S-' + 6 digits, one per Student Database item, ordered by Students 'Enrolled'
     (if blank: Students 'First Day'; if both blank: last), same date → lower Students 'ID' first.
     Never change an ID once loaded.
IDs are always generated over ALL records (never per test subset), so a record gets the same ID in
every run on the same export.
"""
from datetime import date

from core.rules import calendly_date, is_bulk_import, to_date, unix_to_date

ENROLLED = {"Current Student", "Past Student", "Graduate"}
FAR_FUTURE = date(9999, 12, 31)         # 'no date' sorts after every real date


def _int(v):
    return int(v) if str(v).strip().isdigit() else 0


# ── B1 #17 Inquiry Date ─────────────────────────────────────────────────────
def inquiry_date(pipelines):
    """B1 #17: earliest of Pipelines 'Date & Time Initiated' and 'Date Added' (latest pipeline, C9;
    ignore a 'Date Added' on 4-7-2022). If still blank: the date inside 'Calendly Booking Details' (C6).
    pipelines: LATEST FIRST (core.families order)."""
    for p in pipelines:                                    # C9: latest pipeline, else next latest with a value
        added = to_date(p.get("Date Added"))
        if added and is_bulk_import("Pipelines", added):
            added = None
        dates = [d for d in (to_date(p.get("Date & Time Initiated")), added) if d]
        if dates:
            return min(dates)
    for p in pipelines:
        d = calendly_date(p.get("Calendly Booking Details"))
        if d:
            return d
    return None


def _calendly(pipelines):
    for p in pipelines:                                    # C9
        d = calendly_date(p.get("Calendly Booking Details"))
        if d:
            return d
    return None


# ── B1 #16 Lead Created Date ────────────────────────────────────────────────
def lead_created_date(contact, pipelines, students):
    """B1 #16 (contact=None for an orphan item):
    1) earliest Students 'Date First Contacted TCM' among the family's students;
    2) if none: Contacts 'Date Added (Unix)' (C4) — unless it is a bulk-import date (C5);
    3) if none (or bulk-import date): the earliest of 'Inquiry Date' and the Calendly date;
    4) if still none: use the bulk-import date."""
    firsts = [d for d in (to_date(s.get("Date First Contacted TCM")) for s in students) if d]
    if firsts:
        return min(firsts)
    bulk = None
    if contact is not None:
        added = unix_to_date(contact.get("Date Added (Unix)"))
        if added and not is_bulk_import("Contacts", added):
            return added
        bulk = added
    third = [d for d in (inquiry_date(pipelines), _calendly(pipelines)) if d]
    if third:
        return min(third)
    return bulk


# ── C14 Account IDs ─────────────────────────────────────────────────────────
def leads_items(fams):
    """Every Leads item: ('family', contact_id, Family) and ('orphan', 'Pipelines'|'Students' + ':' + ID, Orphan)."""
    items = [("family", cid, f) for cid, f in fams.families.items()]
    items += [("orphan", f"{o.file}:{o.record_id}", o) for o in fams.orphans]
    return items


def item_lead_created(kind, obj):
    if kind == "family":
        return lead_created_date(obj.contact, obj.pipelines, obj.students)
    if obj.file == "Pipelines":
        return lead_created_date(None, [obj.row], [])
    return lead_created_date(None, [], [obj.row])


def account_ids(fams):
    """{item key: 'A-000001'} for every Leads item (families by Contact ID, orphans by 'File:ID')
    + {item key: Lead Created Date}."""
    rows, created = [], {}
    for kind, key, obj in leads_items(fams):
        d = item_lead_created(kind, obj)
        created[key] = d
        if kind == "family":
            sort = (d or FAR_FUTURE, 0, _int(key), 0)
        else:   # 'Family unknown' after the others with the same date; lower Pipelines/Students 'ID' first
            sort = (d or FAR_FUTURE, 1, _int(obj.record_id), 0 if obj.file == "Pipelines" else 1)
        rows.append((sort, key))
    rows.sort()
    return {key: f"A-{i:06d}" for i, (_s, key) in enumerate(rows, 1)}, created


# ── C14 Student IDs ─────────────────────────────────────────────────────────
def student_ids(fams):
    """{Students 'ID': 'S-000001'} for every ever-enrolled student (Student Database item):
    families' students + orphan students (Partners' students are excluded, C18)."""
    students = [s for f in fams.families.values() for s in f.students]
    students += [o.row for o in fams.orphans if o.file == "Students"]
    enrolled = [s for s in students if s.get("Student Status") in ENROLLED]

    def key(s):
        d = to_date(s.get("Enrolled")) or to_date(s.get("First Day"))
        return (d or FAR_FUTURE, _int(s["ID"]))
    enrolled.sort(key=key)
    return {s["ID"]: f"S-{i:06d}" for i, s in enumerate(enrolled, 1)}
