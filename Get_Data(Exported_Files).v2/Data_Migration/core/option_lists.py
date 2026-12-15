"""Tab 11 OPTION LISTS (guide 12/09/26 rev 9) + the mapping rules that use them.

  • SCHOOL  (Part A1, 221 labels, last 'Other', column 5 = district) — B1b #4 'School', B2 #11 'School'
  • OLD SCHOOL NAMES (Part A1b) — Ontraport name / 'School - Other' text → label
  • STATE   (Part A2, 66 labels) — B1 #53 'Primary State', #75 'Secondary State'
  • DISTRICT of a school label — B2 #13 'School District' (fill a blank district only)

One module so the label plan (core/labels.py) and the staging builder (core/transform.py) apply the SAME rule.
"""
import re

from tools.build_models import option_lists

_LISTS = option_lists()
SCHOOLS = _LISTS["School"]                       # exact labels, sheet order
STATES = _LISTS["State"]
SCHOOL_DISTRICT = _LISTS["School district"]      # label → district (Harrison's list)
OLD_SCHOOL_NAMES = _LISTS["Old school names"]    # old name (lower) → label

# ── STATE (B1 #53 'What to do') ─────────────────────────────────────────────
# "'Distric', 'District of Columbia' or 'DC' → D.C. · 'Va' → Virginia · 'Arlingt' → Virginia · 'Washington' when the
#  City is Arlington → Virginia · any other two-letter US code (e.g. MD, TX) → that state's label ·
#  'My State is not listed' → Other. Any other state is used as its own label."
US_CODES = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado",
    "CT": "Connecticut", "DE": "Delaware", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho",
    "IL": "Illinois", "IN": "Indiana", "IA": "Iowa", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana",
    "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota",
    "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada",
    "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York", "NC": "North Carolina",
    "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania",
    "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas",
    "UT": "Utah", "VT": "Vermont", "VA": "Virginia", "WA": "Washington", "WV": "West Virginia",
    "WI": "Wisconsin", "WY": "Wyoming", "PR": "Puerto Rico", "DC": "D.C.",
}
STATE_WORDS = {"distric": "D.C.", "district of columbia": "D.C.", "dc": "D.C.", "va": "Virginia",
               "arlingt": "Virginia", "my state is not listed": "Other"}


def state_label(state, city=""):
    """Export State value → the State label (B1 #53). Returns '' for blank; an unknown state is returned as is
    (it is added as its own label: '— plus any other state found in the export')."""
    s = (state or "").strip()
    if not s:
        return ""
    low = s.lower()
    if low in STATE_WORDS:
        return STATE_WORDS[low]
    if low == "washington" and (city or "").strip().lower() == "arlington":
        return "Virginia"
    if len(s) == 2 and s.upper() in US_CODES:
        return US_CODES[s.upper()]
    for lab in STATES:                                   # same text, ignore case
        if lab.lower() == low:
            return lab
    return s


# ── SCHOOL (B1b #4 / B2 #11 'What to do') ───────────────────────────────────
def _norm(x):
    return re.sub(r"\s+", " ", (x or "").strip()).lower()


def _school_names(label):
    """Names a 'School - Other' text may match for one label: the label, the name before its brackets, and each
    name inside them (comma-separated; 'formerly' dropped)."""
    names = {_norm(label)}
    m = re.match(r"^(.*?)\s*\((.*)\)\s*$", label)
    if m:
        names.add(_norm(m.group(1)))
        for part in re.split(r",|\bor\b", m.group(2)):
            part = re.sub(r"^\s*formerly\s+", "", part.strip(), flags=re.I)
            if part.strip():
                names.add(_norm(part))
    return names


_BY_NAME = {}
for _lab in SCHOOLS:
    if _lab == "Other":
        continue
    for _n in _school_names(_lab):
        _BY_NAME.setdefault(_n, set()).add(_lab)


def school_from_name(name):
    """Students 'School Name' → label with the same text (ignore case) or via the old-name map (Part A1b).
    Returns (label or '', how)."""
    n = _norm(name)
    if not n:
        return "", ""
    for lab in SCHOOLS:
        if _norm(lab) == n:
            return lab, "same text"
    if n in OLD_SCHOOL_NAMES:
        return OLD_SCHOOL_NAMES[n], "old-name map (tab 11 Part A1b)"
    return "", ""


def school_from_other(text):
    """'School - Other' text → one school label, or '' (no match, or a text that fits more than one label)."""
    n = _norm(text)
    if not n:
        return ""
    hits = set()
    for lab in SCHOOLS:
        if lab != "Other" and _norm(lab) == n:
            hits.add(lab)
    hits |= _BY_NAME.get(n, set())
    if n in OLD_SCHOOL_NAMES:
        hits.add(OLD_SCHOOL_NAMES[n])
    return next(iter(hits)) if len(hits) == 1 else ""


def school_label(school_name, school_other):
    """Full B1b #4 / B2 #11 rule. Returns (label or '', unknown_value or '').
    unknown_value is set when 'School Name' is neither a label nor an old name (→ blank + Legacy Note + log, C12)."""
    if not (school_name or "").strip():
        return "", ""
    lab, _how = school_from_name(school_name)
    if not lab:
        return "", school_name.strip()
    if lab == "Other":
        better = school_from_other(school_other)
        return (better or "Other"), ""
    return lab, ""


def district_for_school(label):
    """B2 #13: district of a School label from Part A1 column 5 (only for a label other than 'Other')."""
    if not label or label == "Other":
        return ""
    return SCHOOL_DISTRICT.get(label, "")
