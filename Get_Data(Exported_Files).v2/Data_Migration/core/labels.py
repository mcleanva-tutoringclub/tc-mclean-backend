"""Final label lists for Status / Dropdown columns (guide C12 + B-tab 'Labels (exact)').

C12: if a column's labels say 'plus any other value found in the export' / 'every distinct value',
those labels must be CREATED BEFORE loading (the load never creates labels). This module:
  • starts from the exact labels in the guide (model.py 'labels'),
  • resolves 'Same labels as <column>',
  • adds the distinct values found in our data for columns that allow it, after the guide's own
    value fixes (e.g. State 'Distric' → D.C., Country 'Unite' → United States),
and reports every added label so it can be reviewed (output/label_plan.csv).
"""
import re

from core.rules import split_multi

FILE_RE = re.compile(r"^(.*?)\s*\((Contacts|Pipelines|Students)\)\s*$", re.S)
EXTRA_WORDS = ("plus any other", "every distinct", "every other", "any other value", "until you have it")

# Value fixes written in the guide rules (B1 #53/#55/#75/#77); applied before adding extra labels.
# State: the full B1 #53 map (D.C., two-letter codes, 'My State is not listed' → Other …) lives in core/option_lists.
VALUE_FIXES = {
    "country": {"unite": "United States"},
}


def parse_sources(source):
    """'A; B (Students); C (Contacts)' → [('Students','A'), ('Students','B'), ('Contacts','C')]."""
    out, pending = [], []
    for part in re.split(r";\s*(?=(?:[^\"]*\"[^\"]*\")*[^\"]*$)", source.replace("\r", "")):
        part = re.sub(r"^\[\d\]\s*", "", part.strip())
        if not part:
            continue
        m = FILE_RE.match(part)
        if m:
            out += [(m.group(2), x) for x in pending + [m.group(1).strip()]]
            pending = []
        else:
            pending.append(part)
    return out


def _fix(column_name, value):
    if column_name in ("Primary State", "Secondary State"):
        from core.option_lists import state_label
        return state_label(value)
    if "Country" in column_name:
        return VALUE_FIXES["country"].get(value.strip().lower(), value)
    return value


def plan_labels(model_columns, data):
    """Return {column name: {'labels': [...], 'added': [...], 'note': str}} for status/dropdown columns.
    data: {'Contacts': df, 'Pipelines': df, 'Students': df} (our Step 3 data)."""
    by_name = {c["name"]: c for c in model_columns}
    plans = {}
    for c in model_columns:
        if c["monday_type"] not in ("status", "dropdown"):
            continue
        raw = c["labels_raw"]
        labels = list(c["labels"])
        note = ""
        # 'Same labels as X' or 'Same labels as X: a; b; c' (rev 3: the list itself is written out)
        m = re.match(r"Same labels as ([^:]+?)\s*(?::|$)", raw.strip())
        if m:
            ref = by_name.get(m.group(1).strip())
            if not labels:
                # the referenced column's FINAL list (incl. values it added from the export) — identical label sets
                labels = list(plans[ref["name"]]["labels"]) if ref and ref["name"] in plans else \
                    (list(ref["labels"]) if ref else [])
            elif ref and labels != list(ref["labels"]):
                note = f"! written list differs from {m.group(1).strip()!r}; "
            note += f"labels of {m.group(1).strip()!r}"
        added = []
        wants_extra = any(w in (raw + " " + c["labels_extra"]).lower() for w in EXTRA_WORDS)
        if m and by_name.get(m.group(1).strip()):
            ref = by_name[m.group(1).strip()]
            wants_extra = wants_extra or any(w in (ref["labels_raw"] + " " + ref["labels_extra"]).lower()
                                             for w in EXTRA_WORDS)
        if wants_extra:
            sources = parse_sources(c["source"])
            if "School" in c["name"] and "Harrison" in raw:
                sources = [(f, col) for f, col in sources if col == "School Name"]
                if "Other" not in labels:
                    labels.append("Other")
            multi = "Several choices" in c["settings"] or "tag" in c["name"].lower()
            known = {x.lower() for x in labels}
            for file, col in sources:
                if file not in data or col not in data[file].columns:
                    continue
                for value in data[file][col]:
                    if not str(value).strip():
                        continue
                    parts = split_multi(value) if multi else [str(value).strip()]
                    for p in parts:
                        p = _fix(c["name"], p)
                        if not p or p.startswith("[") or len(p) > 255:
                            continue
                        if p.lower() not in known:
                            known.add(p.lower())
                            labels.append(p)
                            added.append(p)
            note = (note + "; " if note else "") + f"+{len(added)} value(s) found in the export"
        plans[c["name"]] = {"labels": labels, "added": added, "note": note}
    return plans
