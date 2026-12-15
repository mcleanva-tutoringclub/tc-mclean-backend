"""Build families (guide Step 6): rules C7, C9, C18, C19.

    fam = build_families(data)       # data = {'Contacts': df, 'Pipelines': df, 'Students': df}
    fam.families      -> {contact_id: Family}           (Partners excluded, C18)
    fam.orphans       -> [Orphan]                        (C19: one 'Family unknown' Leads item each)
    fam.excluded      -> [contact_id]                    (C18, logged EXCLUDED)
"""
from dataclasses import dataclass, field

from core.rules import family_number, to_date


@dataclass
class Family:
    contact_id: str
    contact: dict                                   # the Contacts row
    pipelines: list = field(default_factory=list)   # Pipelines rows, LATEST FIRST (C9)
    students: list = field(default_factory=list)    # Students rows, ordered by Students 'ID'

    @property
    def latest_pipeline(self):
        return self.pipelines[0] if self.pipelines else None

    def first_from_pipelines(self, column):
        """C9: value from the latest pipeline; if blank there, the next latest that has one."""
        for p in self.pipelines:
            if str(p.get(column, "")).strip():
                return p[column]
        return ""


@dataclass
class Orphan:
    file: str            # 'Pipelines' or 'Students'
    record_id: str       # Pipelines 'ID' / Students 'ID'
    row: dict

    @property
    def item_name(self):
        """C19 item names."""
        if self.file == "Pipelines":
            return f"Family unknown – Pipeline {self.record_id}"
        name = f"{self.row.get('First Name', '').strip()} {self.row.get('Last Name', '').strip()}".strip()
        return f"Family unknown – {name}" if name else f"Family unknown – Student {self.record_id}"


@dataclass
class Families:
    families: dict
    orphans: list
    excluded: list


def _pipeline_sort_key(p):
    """C9: latest = latest 'Date & Time Initiated'; if blank, latest 'Date Added'."""
    d = to_date(p.get("Date & Time Initiated")) or to_date(p.get("Date Added"))
    return (d is not None, d or 0, int(p["ID"]) if str(p.get("ID", "")).isdigit() else 0)


def build_families(data, log=None):
    """log: optional callable(step, file, ontraport_id, issue_type, detail)."""
    log = log or (lambda *a, **k: None)
    contacts = data["Contacts"].to_dict("records")

    excluded = [c["Contact ID"] for c in contacts if c.get("Family Status", "").strip() == "Partner"]
    for cid in excluded:                                                     # C18
        log("6", "Contacts", cid, "EXCLUDED", "Family Status = Partner (C18)")
    families = {c["Contact ID"]: Family(c["Contact ID"], c)
                for c in contacts if c["Contact ID"] not in excluded}

    orphans = []
    for file, attr in (("Pipelines", "pipelines"), ("Students", "students")):
        for row in data[file].to_dict("records"):
            num = family_number(row.get("Primary Contact"))
            if num in excluded:                                              # C18: Partner's records
                log("6", file, row["ID"], "EXCLUDED", f"belongs to Partner contact {num} (C18)")
                continue
            if num and num != "0" and num in families:
                getattr(families[num], attr).append(row)
            else:                                                            # C19
                orphans.append(Orphan(file, row["ID"], row))
                log("6", file, row["ID"], "NO_FAMILY_MATCH", f"family number {num!r} (C19)")

    for fam in families.values():
        fam.pipelines.sort(key=_pipeline_sort_key, reverse=True)
        fam.students.sort(key=lambda s: int(s["ID"]) if str(s["ID"]).isdigit() else 0)
    return Families(families, orphans, excluded)
