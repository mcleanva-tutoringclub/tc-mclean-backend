"""COLUMN SCHEMA — reads the schema folder (config.SCHEMA_DIR, built by tools/build_schema.py) and says whether a cell
holds the kind of value its column must hold.

    check(schema_key, value)  → Verdict(ok, problem, looks_like)
    looks_like(value, exclude) → the other schemas this value belongs to (e.g. a school name found in 'Grade Level')

problem:
  ''               the value fits its column (a value, an accepted spelling or an old name)
  COLUMN_MISMATCH  the value belongs to another column's schema (shifted / mixed-up columns)
  PERSON_NAME      the value is a student / guardian / staff name
  NOT_IN_SCHEMA    neither (unknown value)
The loader still follows the guide for every flagged value (C12: blank + Legacy Note + UNKNOWN_VALUE); this module
only adds WHERE the value seems to belong, so the item can be targeted and corrected in Monday later.
"""
import json
import re
from dataclasses import dataclass, field
from functools import lru_cache

import config

# values that are legal in several lists — they never prove a value sits in the wrong column
SHARED = {"other", "n/a", "na", "none", "unknown", "lead", ""}


def norm(x):
    return re.sub(r"\s+", " ", str(x or "").replace("​", "")).strip().lower()


@lru_cache(maxsize=1)
def schemas():
    out = {}
    for p in sorted(config.SCHEMA_DIR.glob("*.json")):
        s = json.loads(p.read_text(encoding="utf-8"))
        s["_values"] = {norm(v) for v in s["values"]}
        s["_aliases"] = {norm(k) for k in s["aliases"]}
        out[p.stem] = s
    if not out:
        raise SystemExit(f"No schema files in {config.SCHEMA_DIR} — run tools/build_schema.py first.")
    return out


_PEOPLE = set()


def set_people(names):
    """Full names (student / guardian / staff) that must never be a school, grade, district … value."""
    _PEOPLE.clear()
    _PEOPLE.update(n for n in (norm(x) for x in names) if n and " " in n)


def fits(key, value):
    s = schemas()[key]
    n = norm(value)
    return n in s["_values"] or n in s["_aliases"]


def looks_like(value, exclude=None):
    n = norm(value)
    if n in SHARED:
        return []
    return [s["name"] for k, s in schemas().items() if k != exclude and (n in s["_values"] or n in s["_aliases"])]


@dataclass
class Verdict:
    ok: bool
    problem: str = ""
    looks_like: list = field(default_factory=list)

    def text(self):
        if self.ok:
            return ""
        if self.problem == "COLUMN_MISMATCH":
            return f"COLUMN_MISMATCH: value belongs to {' / '.join(self.looks_like)}"
        if self.problem == "PERSON_NAME":
            return "PERSON_NAME: value is a person's name"
        return "NOT_IN_SCHEMA: not a known value of this column"


def check(key, value, mode="strict"):
    if not norm(value):
        return Verdict(True)
    if fits(key, value):
        return Verdict(True)
    other = looks_like(value, exclude=key)
    if other:
        return Verdict(False, "COLUMN_MISMATCH", other)
    if norm(value) in _PEOPLE:
        return Verdict(False, "PERSON_NAME")
    if mode == "detect":
        return Verdict(True)                         # free-text column: only a wrong-column value is flagged
    return Verdict(False, "NOT_IN_SCHEMA")


def key_for_monday_column(column):
    """Schema key of a Monday column name (e.g. 'School District' → 'school_district'), or None."""
    for k, s in schemas().items():
        if any(m.split(" · ", 1)[-1] == column for m in s["monday_columns"]):
            return k
    return None


def hint(column, value):
    """Text added to an UNKNOWN_VALUE log detail: where the value seems to belong (or '')."""
    try:
        other = looks_like(value, exclude=key_for_monday_column(column))
    except SystemExit:
        return ""
    if other:
        return f" · COLUMN_MISMATCH: value belongs to {' / '.join(other)}"
    if norm(value) in _PEOPLE:
        return " · PERSON_NAME"
    return ""
