"""Guide tab 6 FIELD MAP — every Ontraport export column → where it goes (guide 12/09/26 rev 9).

Columns of the tab: File · Export column (exact header) · Goes to · Monday board · Monday column · Also used for · See.
'Goes to' values: COLUMN · LEGACY NOTE · UPDATES · CONSENTS FILE · NOT MIGRATED · JOIN KEY ONLY.
(Contacts 152 · Pipelines 132 · Students 470 = 754 export columns; rev 9 added Students 'Application 1–10' as COLUMN.)

Used for the guide Step 5 header check ("tidy the header names with rule C2, then check every header in tab 6
exists; missing header → stop and tell Bilal; ignore any extra column that is not in tab 6") and for 'Nothing is
lost' (START HERE rule 1). Until rev 9 this came from the Final Boards F6 index; tab 6 now exists and wins.
"""
import csv
from collections import Counter
from functools import lru_cache

import config
from core.rules import tidy

FIELD_MAP_PATH = config.FIELD_MAP_CSV
FILES = ("Contacts", "Pipelines", "Students")


@lru_cache(maxsize=1)
def rows():
    """[{file, field, goes_to, board, monday_column, also_used_for, see}] in tab-6 order."""
    out = []
    with open(FIELD_MAP_PATH, encoding="utf-8-sig", newline="") as f:
        for r in csv.reader(f):
            if len(r) < 5 or r[0] not in FILES or not r[1].strip():
                continue
            r = r + [""] * (7 - len(r))
            # Step 2/5 + C2: headers are tidied with rule C2 before matching (8 consent headers' encoding).
            out.append({"file": r[0], "field": tidy(r[1]), "goes_to": r[2].strip(), "board": r[3].strip(),
                        "monday_column": r[4].strip(), "also_used_for": r[5].strip(), "see": r[6].strip()})
    return out


def approved_headers():
    """{file: [tab-6 headers]} — guide Step 5 'every header in tab 6 must exist'."""
    out = {}
    for r in rows():
        out.setdefault(r["file"], []).append(r["field"])
    return out


def by_goes_to(value):
    """Rows whose 'Goes to' equals value (e.g. 'LEGACY NOTE', 'NOT MIGRATED', 'CONSENTS FILE')."""
    return [r for r in rows() if r["goes_to"] == value]


def consents_fields():
    """Students columns marked 'CONSENTS FILE' (tab 8 Historical_Consents.xlsx; 16 expected)."""
    return [r["field"] for r in by_goes_to("CONSENTS FILE") if r["file"] == "Students"]


def step5_check(data):
    """Step 5 on the data read with C1: {file: {'rows', 'missing', 'extra', 'duplicate_ids'}}.
    data columns are tidied with C2 before matching (the readers already apply C2 to values, not headers)."""
    want = approved_headers()
    out = {}
    for f in FILES:
        df = data[f]
        have = {tidy(c) for c in df.columns}
        rid = config.RECORD_ID[f]
        counts = Counter(df[rid]) if rid in df.columns else Counter()
        dup = sorted(x for x, n in counts.items() if n > 1)
        out[f] = {"rows": len(df), "missing": [h for h in want.get(f, []) if h not in have],
                  "extra": sorted(h for h in have if h not in set(want.get(f, []))), "duplicate_ids": dup}
    return out
