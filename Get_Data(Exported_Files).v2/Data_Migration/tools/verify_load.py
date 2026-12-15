"""READ-BACK CHECK — every loaded item is read from Monday and compared, column by column, with the value the
guide rules produce from the export (core/transform.py). Also checks group, item name and links K1–K6.

    python Data_Migration/tools/verify_load.py --sample      → output/verify_report.csv + summary

A mismatch means Monday holds something other than what the rule computed (or rejected it: see migration_log).
"""
import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import config                                                       # noqa: E402
from core import legacy_builder as LB, transform as T               # noqa: E402
from core.families import build_families                            # noqa: E402
from core.monday_api import MondayAPI                               # noqa: E402
from core.readers import read_all                                   # noqa: E402
from tools.migrate import (CP, FD, LEADS, RELS, SD, SUB, TS, first_families, live_labels, pick_sample, select_records,  # noqa: E402
                           read_item_map, run)
from tools.monday_setup import load_model                           # noqa: E402

OUT = config.OUTPUT_DIR / "verify_report.csv"


def norm(s):
    return re.sub(r"\s+", " ", str(s or "").replace("​", "")).strip().lower()   # U+200B: see monday_values


def expected_text(c, v):
    t = c["monday_type"]
    if v in (None, "", [], False):
        return ""
    if t == "dropdown":
        return ", ".join(v if isinstance(v, list) else [v])
    if t == "date":
        return v.isoformat() if hasattr(v, "isoformat") else str(v)
    if t == "checkbox":
        return "v"
    if t == "link":
        return v[0] if isinstance(v, tuple) else v
    return str(v)


def same(c, exp, got_text, got_value):
    t = c["monday_type"]
    if t == "numbers":
        try:
            return (exp == "" and got_text == "") or float(exp) == float(got_text)
        except ValueError:
            return norm(exp) == norm(got_text)
    if t == "phone":
        return re.sub(r"\D", "", exp) == re.sub(r"\D", "", got_text)
    if t == "checkbox":
        checked = bool(got_value) and json.loads(got_value).get("checked") in (True, "true")
        return (exp == "v") == checked
    if t == "link":
        url = json.loads(got_value).get("url", "") if got_value else ""
        return norm(exp) == norm(url)
    if t == "long_text":
        return norm(exp) == norm(got_text)
    if t == "dropdown":
        return sorted(norm(x) for x in exp.split(", ") if x) == sorted(norm(x) for x in got_text.split(", ") if x)
    return norm(exp) == norm(got_text)


def fetch(api, ids_):
    out = {}
    ids_ = [int(x) for x in ids_ if x]
    for i in range(0, len(ids_), 25):              # items(ids:) returns max 25 per page
        q = (f"query {{ items(ids: [{','.join(map(str, ids_[i:i + 25]))}]) {{ id name group {{ title }} "
             "column_values { id text value ... on BoardRelationValue { linked_item_ids } } } }")
        for it in api.query(q)["items"]:
            out[it["id"]] = it
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", action="store_true")
    ap.add_argument("--first", type=int, default=0, help="the same first N families as migrate.py --first N")
    ap.add_argument("--records", default="", help="the same records as migrate.py --records")
    a = ap.parse_args()
    api = MondayAPI(dry_run=False)
    data = read_all()
    models = {r: load_model(r) for r in RELS}
    labels = live_labels(api, models)
    fams = build_families(data)
    ctx = T.Ctx(models, labels, fams, lambda *x, **k: None)
    if a.records:
        families, orphans = select_records(fams, a.records)
    elif a.first:
        families, orphans = first_families(fams, a.first), []
    elif a.sample:
        families, orphans, _f, _s = pick_sample(fams, ctx)
    else:
        families, orphans = list(fams.families.values()), fams.orphans
    plan = run(api, fams, ctx, models, families, orphans, yes=False)
    imap = read_item_map()

    checks = []   # (rel, key, staged, legacy_col, item_id, expected links)
    for p in plan:
        lead = imap.get(("Leads Pipeline", p["file"], p["oid"]))
        checks.append((LEADS, p["oid"], p["leads"], "Legacy Note (Family)", lead, {}))
        fd = imap.get(("Family Database", "Contacts", p["oid"])) if p["fd"] else None
        if p["fd"]:
            checks.append((FD, p["oid"], p["fd"], None, fd, {"Leads Pipeline": lead}))
        for sid, st in p["subs"].items():
            checks.append((SUB, sid, st, "Legacy Note (Student)",
                           imap.get(("Leads Pipeline — Subitems", "Students", sid)), {}))
        for sid, st in p["sds"].items():
            links = {"Leads Student Row": imap.get(("Leads Pipeline — Subitems", "Students", sid)),
                     "Family Database": fd, "Leads Pipeline": lead if p["kind"] == "family" else None}
            checks.append((SD, sid, st, "Legacy Note (Student)", imap.get(("Student Database", "Students", sid)), links))
        sd_of = lambda sid: imap.get(("Student Database", "Students", sid)) if sid in p["sds"] else None
        for sid, st in p["tss"].items():
            checks.append((TS, sid, st, None, imap.get(("Test Scores", "Students", sid)), {"Student": sd_of(sid)}))
        for sid, st in p["cps"].items():
            checks.append((CP, sid, st, None, imap.get(("College Planning", "Students", sid)), {"Student": sd_of(sid)}))

    items = fetch(api, [c[4] for c in checks])
    rows, stats = [], Counter()
    for rel, key, st, legacy_col, iid, links in checks:
        board = models[rel].BOARD["name"]
        if not iid or str(iid) not in items:
            rows.append({"board": board, "key": key, "item_id": iid or "", "column": "(item)", "ok": "MISSING"})
            stats[(board, "MISSING")] += 1
            continue
        it = items[str(iid)]
        got = {cv["id"]: cv for cv in it["column_values"]}
        cols = {c["name"]: c for c in models[rel].COLUMNS}
        res = [("(name)", st.name, it["name"], norm(st.name) == norm(it["name"]))]
        if rel != SUB:
            res.append(("(group)", st.group, it["group"]["title"], st.group == it["group"]["title"]))
        vals = dict(st.values)
        if legacy_col:
            vals[legacy_col] = LB.note(st.legacy_lines, st.rule_lines) or None
        for name, v in vals.items():
            c = cols[name]
            if c["monday_type"] in ("people", "mirror", "formula", "board_relation"):
                continue
            exp = expected_text(c, v)
            g = got.get(c["column_id"], {})
            if c["monday_type"] == "long_text" and len(exp) > T.rules.LONG_TEXT_LIMIT:
                exp = T.rules.fit_long_text(exp, name)[0]
            res.append((name, exp, g.get("text") or "", same(c, exp, g.get("text") or "", g.get("value"))))
        for name, want in links.items():
            g = got.get(cols[name]["column_id"], {})
            have = [str(x) for x in (g.get("linked_item_ids") or [])]
            res.append((f"link: {name}", want or "", ",".join(have), (str(want) in have) if want else not have))
        for col, exp, gv, ok in res:
            stats[(board, "ok" if ok else "DIFF")] += 1
            rows.append({"board": board, "key": key, "item_id": iid, "column": col, "expected": exp,
                         "monday": gv, "ok": "ok" if ok else "DIFF"})
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["board", "key", "item_id", "column", "expected", "monday", "ok"])
        w.writeheader()
        w.writerows(rows)
    print(f"→ {OUT}")
    for (board, k), n in sorted(stats.items()):
        print(f"  {board:<28} {k:<8} {n}")
    diffs = Counter((r["board"], r["column"]) for r in rows if r["ok"] != "ok")
    if diffs:
        print("Columns with differences:")
        for (b, c), n in diffs.most_common(40):
            print(f"  {b} · {c}: {n}")


if __name__ == "__main__":
    from core import runlog
    with runlog.capture("verify_load.py " + " ".join(sys.argv[1:])):
        main()
