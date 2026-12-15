"""MIGRATION LOADER (guide Step 9, tab 5 L1 → L7) — every column per its B-tab row (core/transform.py).

    python Data_Migration/tools/migrate.py --sample                 # preview a stratified ~100/100/100 TEST sample
    python Data_Migration/tools/migrate.py --sample --yes           # load that sample into the TEST boards
    python Data_Migration/tools/migrate.py --reset --yes            # delete every item loaded (item_map.csv)

The SAMPLE (TEST only) picks families so that every Leads Stage group that exists in our data, 'Needs Review'
orphans (pipeline + student), every Student Status, Test Scores / College Planning students and the edge cases
(multi-pipeline families, NOTES_NOT_SPLIT, C22 long text, photo permission all three, 3rd/4th contacts, C12 unknown
values, Event Visitor) are covered. A family is always loaded WHOLE (its Contacts row + all its pipelines + all its
students), because the guide's rules work per family. IDs (C14) are computed over ALL records, so they are the
real IDs. Without --sample every family is loaded (LIVE run — only when Bilal says so).

Load order (tab 5): L1 Leads items (group = Stage) · L2 subitems · L3 Student Database · L4 Family Database ·
L5 Test Scores / College Planning · L6 links K1–K6 from ONE side · L7 Updates (C16, + C22 full texts).
Resume: output/item_map.csv — an item already created is never created again; each step can be run again.
Monday rejects a value (C3/C4) → the column is left out, '<column name>: <value>' goes in the Legacy Note,
INVALID_FORMAT is logged and the item is created again. Other errors → API_ERROR, continue.
Outputs: output/crosswalk.csv (one row per export row loaded), output/migration_log.csv, output/item_map.csv,
output/sample_coverage.csv (what the sample covers).
"""
import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import config                                                       # noqa: E402
from core import legacy_builder as LB, logbook, rules, stage_map, transform as T  # noqa: E402
from core.families import Family, build_families                    # noqa: E402
from core.labels import parse_sources, plan_labels                                 # noqa: E402
from core.monday_api import (MondayAPI, MondayAPIError, change_multiple_column_values,  # noqa: E402
                             create_item, create_subitem, create_update)
from core.monday_values import value as mvalue                      # noqa: E402
from core.readers import read_all                                   # noqa: E402
from tools.monday_ids import assert_profile                         # noqa: E402
from tools.monday_setup import load_model                           # noqa: E402
from tools.test_load import all_notes_updates, dedupe_sort, family_updates, student_updates  # noqa: E402

LEADS, SUB, SD, FD, TS, CP = ("Leads_Pipeline/model.py", "Leads_Pipeline/model_subitems.py",
                              "Student_Database/model.py", "Family_Database/model.py",
                              "Test_Scores/model.py", "College_Planning/model.py")
RELS = (LEADS, SUB, SD, FD, TS, CP)
ITEM_MAP = config.OUTPUT_DIR / "item_map.csv"
COVERAGE = config.OUTPUT_DIR / "sample_coverage.csv"
ENROLLED = T.ENROLLED

# Sample quotas per Leads Stage (families). Small groups: all of them.
STAGE_QUOTA = {"Enrolled": 22, "Aged Prospect": 12, "Dead": 12, "Event Visitor": 6, "Lead": 8, "Maybe Later": 5}
SMALL_GROUP_ALL = 5
FEATURE_MIN = {"test_scores": 6, "college_planning": 6, "C12_unknown_value": 3}   # edge cases: families each


# ── item map (resume / reset) ───────────────────────────────────────────────
def read_item_map():
    if not ITEM_MAP.exists():
        return {}
    with open(ITEM_MAP, newline="", encoding="utf-8") as f:
        return {(r["board"], r["file"], r["ontraport_id"]): r["item_id"] for r in csv.DictReader(f)}


def map_item(board, item_id, file, ontraport_id):
    ITEM_MAP.parent.mkdir(parents=True, exist_ok=True)
    new = not ITEM_MAP.exists()
    with open(ITEM_MAP, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["board", "item_id", "file", "ontraport_id"])
        w.writerow([board, item_id, file, ontraport_id])


def reset(api, yes):
    items = []
    if ITEM_MAP.exists():
        items = [r["item_id"] for r in csv.DictReader(open(ITEM_MAP, encoding="utf-8"))
                 if r["board"] not in ("Leads Pipeline — Subitems", "UPDATES", "LINKS")]
    print(f"{'Deleting' if yes else 'Would delete'} {len(items)} item(s) (subitems go with their Leads item).")
    if not yes:
        return
    for i in range(0, len(items), config.BATCH_SIZE):
        chunk = items[i:i + config.BATCH_SIZE]
        try:
            api.batch_mutations([f"delete_item(item_id: {int(x)}) {{ id }}" for x in chunk])
        except MondayAPIError:
            for x in chunk:                                   # one by one so one bad id doesn't stop the rest
                try:
                    api.query(f"mutation {{ delete_item(item_id: {int(x)}) {{ id }} }}")
                except MondayAPIError as e:
                    print(f"  {x}: {str(e)[:150]}")
    for p in (ITEM_MAP, config.CROSSWALK_CSV, config.MIGRATION_LOG_CSV):
        if p.exists():
            p.unlink()
    print("Deleted; item_map / crosswalk / migration_log cleared.")


# ── labels: read the board's live labels (C12 — the load never creates labels) ─
def live_labels(api, models):
    """{rel: {column name: {'labels': [...], 'ids': {label: id}}}} from Monday; None if the API doesn't return
    settings. 'ids' (dropdown label IDs) are used to write dropdown values by ID (tab 5 rev 9)."""
    out = {}
    for rel, m in models.items():
        data = None
        for field_ in ("settings_str", "settings"):
            try:
                data = api.query(f"query {{ boards(ids: [{int(m.BOARD['board_id'])}]) {{ columns {{ id title type {field_} }} }} }}")
                break
            except MondayAPIError:
                continue
        if data is None:
            return None
        by_id = {c["id"]: c for c in data["boards"][0]["columns"]}
        out[rel] = {}
        for c in m.COLUMNS:
            if c["monday_type"] not in ("status", "dropdown") or c["column_id"] not in by_id:
                continue
            raw = by_id[c["column_id"]].get("settings_str", by_id[c["column_id"]].get("settings")) or "{}"
            s = json.loads(raw) if isinstance(raw, str) else raw
            labs = s.get("labels")
            ids_ = {}
            if isinstance(labs, dict):                               # status: {"0": "Label", ...}
                names = [x for x in labs.values() if x]
            elif isinstance(labs, list):                             # dropdown: [{"id":1,"name":"Label"}] / label
                names = [x.get("name") or x.get("label") for x in labs if x.get("name") or x.get("label")]
                ids_ = {(x.get("name") or x.get("label")): x.get("id") for x in labs if x.get("id") is not None}
            else:
                names = []
            out[rel][c["name"]] = {"labels": names, "ids": ids_}
    return out


# ── sample (TEST) ───────────────────────────────────────────────────────────
def features(fam, staged_leads, ctx):
    """Edge cases a family covers (used to pick a sample that tests every rule)."""
    f = set()
    S, P, c = fam.students, fam.pipelines, fam.contact
    for s in S:
        f.add("status:" + (T.v(s, "Student Status") or "(blank)"))
        if T.has_test_data(ctx, s):
            f.add("test_scores")
        if T.has_college_data(s):
            f.add("college_planning")
        if any(len(T.v(s, x)) > rules.LONG_TEXT_LIMIT for x in ("PL: Student Concerns / Needs", "Notes")):
            f.add("C22_long_text")
        if all(rules.is_yes(T.v(s, h)) for _f, h in T.sources(ctx, SD, "Photo Permission")[:3]):
            f.add("photo_all_three")
    if len(P) > 1:
        f.add("multi_pipeline")
    if len(S) > 1:
        f.add("multi_student")
    if T.v(c, "First Name (3)") or T.v(c, "Last Name (3)"):
        f.add("3rd_contact")
    if rules.is_yes(T.v(c, "Deceased (2)")):
        f.add("secondary_deceased")
    bad = []
    for row, file, rid in [(c, "Contacts", fam.contact_id)] + [(p, "Pipelines", p["ID"]) for p in P] + [(s, "Students", s["ID"]) for s in S]:
        all_notes_updates(row, file, lambda *a, **k: bad.append(1), rid)
    if bad:
        f.add("NOTES_NOT_SPLIT")
    if staged_leads.rule_lines or any(T.build_subitem(ctx, s, P, c, log=False).rule_lines for s in S):
        f.add("C12_unknown_value")
    if not P:
        f.add("no_pipeline")
    f |= rev9_features(fam, ctx)
    return f


PCT_COLS = None


def rev9_features(fam, ctx):
    """Rules added in guide rev 9 — so the TEST sample exercises each of them (user, 09 Dec 2026)."""
    global PCT_COLS
    from core import option_lists
    f = set()
    S, P, c = fam.students, fam.pipelines, fam.contact or {}
    ps, pst = stage_map.family_pipeline_stage(fam)
    for s in S:
        _st, row, fb = stage_map.student_stage(T.v(s, "Student Status"), ps, pst)
        f.add(f"C23_row:{row:02d}")                                            # every Student Stage row
        if fb:
            f.add("C23_STAGE_FALLBACK")
        lab, _raw = LB.pronouns(T.v(s, "Pronouns"))
        if lab:
            f.add("pronouns_other" if lab == "Other" else "pronouns_mapped")
        name = T.v(s, "School Name")
        lab_s, how = option_lists.school_from_name(name)
        if how.startswith("old-name"):
            f.add("school_old_name_map")
        if lab_s == "Other" and option_lists.school_from_other(T.v(s, "School - Other")):
            f.add("school_other_matched")
        sch, _u = option_lists.school_label(name, T.v(s, "School - Other"))
        if not T.v(s, "School District") and option_lists.district_for_school(sch) and                 T.v(s, "Student Status") in ENROLLED:
            f.add("district_from_school")
        for n in (1, 2):
            if T.v(s, f"Assessment {n} Type").lower() == "br":
                f.add("eval_type_BR")
        if any(T.v(s, x).lower() == "within month" for x in ("Desired Start Automation - Do Not Touch",
                                                               "When do they want to start")):
            f.add("desired_within_month")
        if PCT_COLS is None:
            PCT_COLS = [c_["source"].split(" (")[0] for c_ in ctx.models[TS].COLUMNS
                        if c_["name"].startswith("Composite Percentile")]
        for col in PCT_COLS:
            n_, note, unk = rules.percentile(T.v(s, col)) if T.v(s, col) else (None, None, False)
            if note:
                f.add("C24_percentile_note")
        if T.v(s, "Email") and not rules.valid_email(T.v(s, "Email")):
            f.add("C25_invalid_email")
        if T.v(s, "Student Number") in ("0", "0.0") and not T.v(s, "ST."):
            f.add("legacy_number_zero")
    if T.older_pipeline_lines(P):
        f.add("C9_older_pipeline_lines")
    ppu, pag = T.c9(P, "Package Purchased"), T.c9(P, "Package Agreed (old)")
    if ppu and pag and T.financed(ppu).lower() != T.financed(pag).lower():
        f.add("package_agreed_old_line")
    if any(re.match(r"\s*YTS", T.v(p, x)) for p in P for x in ("Package Purchased", "Package Agreed (old)")):
        f.add("YTS_to_Financed")
    if any(T.rdnp_wording(x) != x for p in P for x in rules.split_multi(T.v(p, "Reason Did Not Proceed"))):
        f.add("rdnp_old_wording")
    if T.v(c, "Bulk Email Status (2)").lower() in ("single opt-in", "transactional only"):
        f.add("email2_optin_mapped")
    for st_col, city_col in (("State", "City"), ("State (2)", "City (2)")):
        raw = T.v(c, st_col)
        if raw and T.state_label(raw, T.v(c, city_col)) != raw:
            f.add("state_mapped")
    for col in ("Email", "Email (2)"):
        if T.v(c, col) and not rules.valid_email(T.v(c, col)):
            f.add("C25_invalid_email")
    if not P and fam.contact and (T.v(c, "Pipeline Stage") or T.v(c, "Pipeline Status")):
        f.add("contacts_pipeline_line_no_pipeline")
    return f


def pick_sample(fams, ctx):
    stage_res = {cid: stage_map.stage_for_family(f) for cid, f in fams.families.items()}
    by_stage = defaultdict(list)
    for cid, r in stage_res.items():
        by_stage[r.stage].append(cid)
    chosen = []

    def take(cid):
        if cid not in chosen:
            chosen.append(cid)

    # 1) every Stage group: round-robin over the deciding C17 row (+ row 19) so each path is tested
    for stage, cids in sorted(by_stage.items()):
        quota = STAGE_QUOTA.get(stage, SMALL_GROUP_ALL)
        lanes = defaultdict(list)
        for cid in sorted(cids, key=lambda x: (-len(fams.families[x].pipelines), int(x))):
            r = stage_res[cid]
            lanes[(r.row, r.row19)].append(cid)
        got = 0
        while got < min(quota, len(cids)):
            for lane in sorted(lanes):
                if lanes[lane] and got < quota:
                    take(lanes[lane].pop(0))
                    got += 1
    # 2) edge cases not yet covered (2 families each)
    feats = {}
    for cid, fam in fams.families.items():
        feats[cid] = features(fam, T.build_leads(ctx, "family", fam), ctx)
    have = Counter(x for cid in chosen for x in feats[cid])
    wanted = sorted({x for fs in feats.values() for x in fs})
    for feat in wanted:
        for cid in sorted(fams.families, key=int):
            if have[feat] >= FEATURE_MIN.get(feat, 2):
                break
            if feat in feats[cid] and cid not in chosen:
                take(cid)
                have.update(feats[cid])
    # 3) orphans (C19 → Needs Review): pipeline + student, incl. an ever-enrolled one and a nameless one
    orph = []
    pip = [o for o in fams.orphans if o.file == "Pipelines"][:3]
    stu = [o for o in fams.orphans if o.file == "Students"]
    enrolled = [o for o in stu if T.v(o.row, "Student Status") in ENROLLED][:2]
    nameless = [o for o in stu if not (T.v(o.row, "First Name") or T.v(o.row, "Last Name"))][:1]
    other = [o for o in stu if o not in enrolled and o not in nameless][:2]
    orph = pip + enrolled + nameless + other
    return [fams.families[c] for c in chosen], orph, feats, stage_res


# ── load ────────────────────────────────────────────────────────────────────
class Loader:
    def __init__(self, api, ctx, models, yes):
        self.api, self.ctx, self.models, self.yes = api, ctx, models, yes
        self.col = {r: {c["name"]: c for c in m.COLUMNS} for r, m in models.items()}
        self.by_id = {r: {c["column_id"]: c for c in m.COLUMNS} for r, m in models.items()}
        self.done = read_item_map()
        self.calls = Counter()

    def cv(self, rel, vals):
        out = {}
        for name, v in vals.items():
            c = self.col[rel].get(name)
            if c is None:
                raise SystemExit(f"{rel}: no column {name!r}")
            if c["monday_type"] in ("mirror", "formula", "name", "subtasks", None):
                continue
            if not config.FILL_PEOPLE_COLUMNS and c["monday_type"] == "people":
                continue                                       # C13: People columns EMPTY in TEST
            if c["monday_type"] == "dropdown" and v:                 # tab 5 rev 9: dropdown values by label ID
                ids_ = (self.ctx.labels.get(rel, {}).get(name) or {}).get("ids") or {}
                vs = v if isinstance(v, (list, tuple)) else [v]
                if ids_ and all(x in ids_ for x in vs):
                    v = [int(ids_[x]) for x in vs]
            j = mvalue(c["monday_type"], v)
            if j is not None:
                if not c["column_id"]:
                    raise SystemExit(f"Column {name!r} has no column_id in {rel} — run monday_setup.py sync")
                out[c["column_id"]] = j
        return out

    def create(self, rel, st, legacy_col, legacy_lines, parent=None, file="", oid=""):
        """Create one item (or subitem). On a value Monday rejects (C3/C4): leave the column out, put
        '<column name>: <value>' in the Legacy Note, log INVALID_FORMAT, try again."""
        board = self.models[rel].BOARD["name"]
        key = (board, file, oid)
        if key in self.done:
            return self.done[key]
        vals = dict(st.values)
        rejected = []
        for name in list(vals):                                    # C25 (rev 9): pre-check email / link values
            c = self.col[rel].get(name)
            val = vals[name]
            if c is None or val in (None, "", []):
                continue
            raw = val[0] if isinstance(val, tuple) else val
            if (c["monday_type"] == "email" and not rules.valid_email(raw)) or \
                    (c["monday_type"] == "link" and not rules.valid_link(raw)):
                vals.pop(name)
                srcs = parse_sources(c.get("source") or "")
                field_ = srcs[0][1] if srcs else name
                rejected.append((field_, str(raw)))
                self.ctx.log("9", file, oid, "INVALID_FORMAT", f"C25 pre-check: {name} is not a valid {c['monday_type']}",
                             field=name, value=str(raw))
        for _attempt in range(8):
            if legacy_col:
                vals[legacy_col] = LB.note(legacy_lines, list(st.rule_lines) + rejected) or None
                if vals[legacy_col] and len(vals[legacy_col]) > rules.LONG_TEXT_LIMIT:      # C22 on the Legacy Note
                    short, full = rules.fit_long_text(vals[legacy_col], legacy_col)
                    vals[legacy_col] = short
                    st.updates.append((None, full))
            colvals = self.cv(rel, vals)
            if parent is not None:
                mut = create_subitem(parent, st.name, colvals)
            else:
                mut = create_item(self.models[rel].BOARD["board_id"], self.models[rel].BOARD["groups"][st.group],
                                  st.name, colvals)
            if not self.yes:
                return None
            try:
                self.calls["create"] += 1
                r = self.api.query("mutation { m: " + mut + " }")["m"]
            except MondayAPIError as e:
                m = re.search(r'column_id\\?"?\s*[:=]\s*\\?"([a-z0-9_]+)', str(e))
                c = self.by_id[rel].get(m.group(1)) if m else None
                if c and c["name"] in vals and vals[c["name"]] not in (None, "", []):
                    bad = vals.pop(c["name"])
                    shown = bad[0] if isinstance(bad, tuple) else ", ".join(bad) if isinstance(bad, list) else bad
                    rejected.append((c["name"], shown))
                    self.ctx.log("9", file, oid, "INVALID_FORMAT", f"Monday rejected {c['name']}: {str(e)[:200]}",
                                 field=c["name"], value=str(shown))
                    continue
                self.ctx.log("9", file, oid, "API_ERROR", str(e)[:500])
                print("  API_ERROR:", str(e)[:300])
                return None
            iid = r["id"]
            map_item(board, iid, file, oid)
            self.done[key] = iid
            return iid
        return None

    def batch(self, kind, muts):
        if not self.yes or not muts:
            return
        self.calls[kind] += (len(muts) + config.BATCH_SIZE - 1) // config.BATCH_SIZE
        for i in range(0, len(muts), config.BATCH_SIZE):
            self._send(kind, muts[i:i + config.BATCH_SIZE])

    def _send(self, kind, chunk):
        try:
            self.api.batch_mutations(chunk)
        except MondayAPIError as e:
            if "REQUEST_MAX_COMPLEXITY_EXCEEDED" in str(e) and len(chunk) > 1:   # tab 5 rev 9: split the batch
                half = len(chunk) // 2
                self._send(kind, chunk[:half])
                self._send(kind, chunk[half:])
                return
            for m in chunk:                                   # one by one → log the bad one, continue
                try:
                    self.api.query("mutation { m: " + m + " }")
                except MondayAPIError as e2:
                    self.ctx.log("9", "", "", "API_ERROR", f"{kind}: {str(e2)[:400]}")


def run(api, fams, ctx, models, families, orphans, yes):
    L = Loader(api, ctx, models, yes)
    plan = []          # per Leads item: dict with everything staged
    for fam in families:
        st = T.build_leads(ctx, "family", fam)
        subs, sds, tss, cps = {}, {}, {}, {}
        for s in fam.students:
            sid = s["ID"]
            subs[sid] = T.build_subitem(ctx, s, fam.pipelines, fam.contact)
            sd = T.build_student_db(ctx, s, fam.contact)
            if T.v(s, "Student Status") in ENROLLED:
                sds[sid] = sd
            else:                                             # C20: SD values → the subitem's Legacy Note
                subs[sid].rule_lines += T.c20_lines(ctx, sd)
            if T.has_test_data(ctx, s):
                tss[sid] = T.build_test_scores(ctx, s)
            if T.has_college_data(s):
                cps[sid] = T.build_college(ctx, s)
        fd = T.build_family_db(ctx, fam, st) if sds else None
        plan.append({"kind": "family", "file": "Contacts", "oid": fam.contact_id, "fam": fam, "leads": st,
                     "subs": subs, "sds": sds, "fd": fd, "tss": tss, "cps": cps})
    for o in orphans:
        ctx.log("6", o.file, o.record_id, "NO_FAMILY_MATCH", f"C19 → own Leads item '{o.item_name}', Needs Review")
        st = T.build_leads(ctx, "orphan", o)
        fam = Family(None, {}, [o.row] if o.file == "Pipelines" else [], [o.row] if o.file == "Students" else [])
        subs, sds, tss, cps = {}, {}, {}, {}
        for s in fam.students:
            sid = s["ID"]
            subs[sid] = T.build_subitem(ctx, s, [])
            sd = T.build_student_db(ctx, s, None)
            if T.v(s, "Student Status") in ENROLLED:
                sds[sid] = sd
            else:
                subs[sid].rule_lines += T.c20_lines(ctx, sd)
            if T.has_test_data(ctx, s):
                tss[sid] = T.build_test_scores(ctx, s)
            if T.has_college_data(s):
                cps[sid] = T.build_college(ctx, s)
        plan.append({"kind": "orphan", "file": o.file, "oid": o.record_id, "fam": fam, "leads": st,
                     "subs": subs, "sds": sds, "fd": None, "tss": tss, "cps": cps})

    # C12 lines of boards without a Legacy Note column: Family DB → the family's Leads Legacy Note;
    # Test Scores / College Planning → the student's Student DB (or subitem) Legacy Note.
    for p in plan:
        if p["fd"] and p["fd"].rule_lines:
            p["leads"].rule_lines += p["fd"].rule_lines
        for sid in list(p["tss"]) + list(p["cps"]):
            for x in (p["tss"].get(sid), p["cps"].get(sid)):
                if x and x.rule_lines:
                    (p["sds"].get(sid) or p["subs"][sid]).rule_lines += x.rule_lines
                    x.rule_lines = []

    print(f"Plan: {len(plan)} Leads items · {sum(len(p['subs']) for p in plan)} subitems · "
          f"{sum(len(p['sds']) for p in plan)} Student DB · {sum(1 for p in plan if p['fd'])} Family DB · "
          f"{sum(len(p['tss']) for p in plan)} Test Scores · {sum(len(p['cps']) for p in plan)} College Planning")
    if not yes:
        return plan

    # L1 Leads items
    for p in plan:
        p["lead_id"] = L.create(LEADS, p["leads"], "Legacy Note (Family)", p["leads"].legacy_lines,
                                file=p["file"], oid=p["oid"])
    print("L1 Leads items done")
    # L2 subitems
    for p in plan:
        p["sub_ids"] = {}
        if not p["lead_id"]:
            continue
        for sid, st in p["subs"].items():
            p["sub_ids"][sid] = L.create(SUB, st, "Legacy Note (Student)", st.legacy_lines, parent=p["lead_id"],
                                         file="Students", oid=sid)
    print("L2 subitems done")
    # L3 Student Database
    for p in plan:
        p["sd_ids"] = {sid: L.create(SD, st, "Legacy Note (Student)", st.legacy_lines, file="Students", oid=sid)
                       for sid, st in p["sds"].items()}
    print("L3 Student Database done")
    # L4 Family Database
    for p in plan:
        p["fd_id"] = L.create(FD, p["fd"], None, [], file="Contacts", oid=p["oid"]) if p["fd"] else None
    print("L4 Family Database done")
    # L5 Test Scores / College Planning
    for p in plan:
        p["ts_ids"] = {sid: L.create(TS, st, None, [], file="Students", oid=sid) for sid, st in p["tss"].items()}
        p["cp_ids"] = {sid: L.create(CP, st, None, [], file="Students", oid=sid) for sid, st in p["cps"].items()}
    print("L5 Test Scores / College Planning done")

    # L6 links — ONE side only (tab 5 K1–K6)
    muts = []
    for p in plan:
        lead = p["lead_id"]
        if p["fd_id"] and lead:
            muts.append(change_multiple_column_values(models[FD].BOARD["board_id"], p["fd_id"],
                                                      L.cv(FD, {"Leads Pipeline": [lead]})))                # K1
        for sid, item in p["sd_ids"].items():
            if not item:
                continue
            v = {}
            if p["kind"] == "family" and lead:
                v["Leads Pipeline"] = [lead]                                                                  # K3
            if p["fd_id"]:
                v["Family Database"] = [p["fd_id"]]                                                           # K2
            if v:
                muts.append(change_multiple_column_values(models[SD].BOARD["board_id"], item, L.cv(SD, v)))
            if p["sub_ids"].get(sid):                     # K4 — rev 9: written from the SUBITEM side
                muts.append(change_multiple_column_values(models[SUB].BOARD["board_id"], p["sub_ids"][sid],
                                                          L.cv(SUB, {"Student Database": [item]})))
        for rel, ids_ in ((TS, p["ts_ids"]), (CP, p["cp_ids"])):                                            # K5, K6
            for sid, item in ids_.items():
                if not item:
                    continue
                if p["sd_ids"].get(sid):
                    muts.append(change_multiple_column_values(models[rel].BOARD["board_id"], item,
                                                              L.cv(rel, {"Student": [p["sd_ids"][sid]]})))
                else:
                    ctx.log("9", "Students", sid, "NO_STUDENT_DB",
                            f"{models[rel].BOARD['name']}: student never enrolled → no link", monday_item_id=item)
    L.batch("links", muts)
    print(f"L6 links done ({len(muts)})")

    # L7 Updates (C16 + C22), oldest first, never twice; skip items already done (resume)
    muts = []
    for p in plan:
        lead = p["lead_id"]
        if lead and ("UPDATES", "Leads", str(lead)) not in L.done:
            ups = dedupe_sort(family_updates(p["fam"], ctx.log) + p["leads"].updates)
            muts += [create_update(lead, b) for _d, b in ups]
            if p["fd"] and p["fd_id"]:
                muts += [create_update(p["fd_id"], b) for _d, b in p["fd"].updates]
            map_item("UPDATES", lead, "Leads", lead)
        for s in p["fam"].students:
            sid = s["ID"]
            target = p["sd_ids"].get(sid) or p["sub_ids"].get(sid)
            if not target or ("UPDATES", "Students", str(target)) in L.done:
                continue
            st = p["sds"].get(sid) or p["subs"][sid]
            extra = list(st.updates) + (p["subs"][sid].updates if p["sds"].get(sid) else [])
            muts += [create_update(target, b) for _d, b in dedupe_sort(student_updates(s, ctx.log) + extra)]
            map_item("UPDATES", target, "Students", target)
            for ids_, stg in ((p["ts_ids"], p["tss"]), (p["cp_ids"], p["cps"])):
                if ids_.get(sid) and stg[sid].updates:
                    muts += [create_update(ids_[sid], b) for _d, b in stg[sid].updates]
    L.batch("updates", muts)
    print(f"L7 Updates done ({len(muts)})")

    # crosswalk — one row per export row (tab 8)
    for p in plan:
        lead, acc = p["lead_id"], p["leads"].values["Account ID"]
        if p["kind"] == "family":
            logbook.record("Contacts", p["oid"], "LOADED" if lead else "FAILED", "Leads Pipeline", lead or "", account_id=acc)
        for pp in p["fam"].pipelines:
            logbook.record("Pipelines", pp["ID"], "LOADED" if lead else "FAILED", "Leads Pipeline", lead or "", account_id=acc)
        for s in p["fam"].students:
            sid = s["ID"]
            sub = p["sub_ids"].get(sid)
            logbook.record("Students", sid, "LOADED" if sub else "FAILED", "Leads Pipeline — Subitems", sub or "", lead or "",
                           account_id=acc, student_id=ctx.student_id.get(sid, "") if sid in p["sds"] else "")
    print("API calls:", dict(L.calls))
    return plan


def coverage(plan, stage_res, feats):
    rows = []
    for p in plan:
        st = p["leads"]
        fam = p["fam"]
        rows.append({"kind": p["kind"], "ontraport_id": p["oid"], "account_id": st.values["Account ID"],
                     "item": st.name, "stage": st.group,
                     "c17_row": stage_res[p["oid"]].row if p["kind"] == "family" else 1,
                     "row19_aged": "yes" if p["kind"] == "family" and stage_res[p["oid"]].row19 else "",
                     "pipelines": len(fam.pipelines), "students": len(fam.students),
                     "student_statuses": ", ".join(T.v(s, "Student Status") for s in fam.students),
                     "student_db": len(p["sds"]), "family_db": "yes" if p["fd"] else "",
                     "test_scores": len(p["tss"]), "college_planning": len(p["cps"]),
                     "features": ", ".join(sorted(feats.get(p["oid"], ()))) if p["kind"] == "family" else "orphan " + p["file"]})
    COVERAGE.parent.mkdir(parents=True, exist_ok=True)
    with open(COVERAGE, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"\nSample → {COVERAGE}")
    print(f"  Contacts rows: {sum(1 for p in plan if p['kind'] == 'family')} · Pipelines rows: "
          f"{sum(len(p['fam'].pipelines) for p in plan)} · Students rows: {sum(len(p['fam'].students) for p in plan)}")
    print("  Stage groups:", dict(Counter(r["stage"] for r in rows).most_common()))
    print("  C17 rows:", dict(sorted(Counter(r["c17_row"] for r in rows).items())),
          "| row 19:", sum(1 for r in rows if r["row19_aged"]))
    print("  Student Status:", dict(Counter(T.v(s, "Student Status") or "(blank)" for p in plan for s in p["fam"].students)))
    print("  Student DB groups:", dict(Counter(st.group for p in plan for st in p["sds"].values())))
    print("  Family DB groups:", dict(Counter(p["fd"].group for p in plan if p["fd"])))
    fc = Counter(x for p in plan if p["kind"] == "family" for x in feats.get(p["oid"], ()) if not x.startswith("status:"))
    print("  Edge cases:", dict(fc))


def first_families(fams, n):
    """The first n families in Contacts file order (C18 partners are not families)."""
    return list(fams.families.values())[:n]


def select_records(fams, spec):
    """--records 'Contacts:24,Students:2049,Pipelines:674' → the family (or C19 orphan) holding each record."""
    families, orphans = [], []
    for part in [x.strip() for x in spec.split(",") if x.strip()]:
        file, rid = part.split(":", 1)
        file = {"Contact": "Contacts", "Pipeline": "Pipelines", "Student": "Students"}.get(file, file)
        hit = None
        for f in fams.families.values():
            rows = {"Contacts": [f.contact], "Pipelines": f.pipelines, "Students": f.students}[file]
            if any(str(r.get(config.RECORD_ID[file])) == rid for r in rows if r):
                hit = f
                break
        if hit is not None:
            if hit not in families:
                families.append(hit)
            continue
        o = next((o for o in fams.orphans if o.file == file and str(o.record_id) == rid), None)
        if o is not None:
            orphans.append(o) if o not in orphans else None
        elif rid in fams.excluded:
            print(f"  {part}: C18 Partner record — not migrated")
        else:
            print(f"  {part}: not found in the export")
    return families, orphans


def reset_records(api, fams, spec, yes):
    """Delete ONLY the items of the families / orphans named in --records (TEST re-run of chosen cases) and drop their
    rows from item_map.csv and crosswalk.csv. Everything else on the boards stays."""
    families, orphans = select_records(fams, spec)
    keys = set()
    for f in families:
        keys.add(("Contacts", str(f.contact_id)))
        keys |= {("Pipelines", str(p["ID"])) for p in f.pipelines}
        keys |= {("Students", str(s["ID"])) for s in f.students}
    keys |= {(o.file, str(o.record_id)) for o in orphans}
    rows = list(csv.DictReader(open(ITEM_MAP, encoding="utf-8"))) if ITEM_MAP.exists() else []
    gone = {r["item_id"] for r in rows if (r["file"], r["ontraport_id"]) in keys and r["board"] not in ("UPDATES", "LINKS")}
    delete = [r["item_id"] for r in rows if r["item_id"] in gone and r["board"] != "Leads Pipeline — Subitems"]
    print(f"{'Deleting' if yes else 'Would delete'} {len(delete)} item(s) of {len(families)} famil(ies) / "
          f"{len(orphans)} orphan(s) (subitems go with their Leads item).")
    if not yes:
        return
    for x in delete:
        try:
            api.query(f"mutation {{ delete_item(item_id: {int(x)}) {{ id }} }}")
        except MondayAPIError as e:
            print(f"  {x}: {str(e)[:150]}")
    keep = [r for r in rows if r["item_id"] not in gone and not (r["board"] in ("UPDATES", "LINKS") and r["ontraport_id"] in gone)]
    with open(ITEM_MAP, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["board", "item_id", "file", "ontraport_id"])
        w.writeheader()
        w.writerows(keep)
    if config.CROSSWALK_CSV.exists():
        cw = list(csv.DictReader(open(config.CROSSWALK_CSV, encoding="utf-8-sig")))
        fields = list(cw[0].keys()) if cw else []
        cw = [r for r in cw if (r["file"], r["ontraport_id"]) not in keys]
        with open(config.CROSSWALK_CSV, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(cw)
    print(f"Deleted; {len(rows) - len(keep)} item_map row(s) removed. Other items untouched.")


def main():
    from core import runlog
    title = "migrate.py " + " ".join(sys.argv[1:])
    with runlog.capture(title):
        _main()


def _main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--yes", action="store_true")
    ap.add_argument("--sample", action="store_true", help="stratified TEST sample (~100 per file)")
    ap.add_argument("--reset", action="store_true")
    ap.add_argument("--first", type=int, default=0,
                    help="TEST: only the first N families in Contacts file order (+ all their pipelines/students)")
    ap.add_argument("--records", default="",
                    help="TEST: only these records + their family, e.g. 'Contacts:24,Students:2049,Pipelines:674'")
    ap.add_argument("--allow-missing-headers", action="store_true",
                    help="TEST only: continue when the Step 5 header check fails (logged, never for LIVE)")
    a = ap.parse_args()
    api = MondayAPI(dry_run=False)
    ws = config.workspace_id()
    if not ws:
        saved = config.MIGRATION_DIR / "monday_workspace.json"
        ws = json.loads(saved.read_text(encoding="utf-8")).get(config.ENVIRONMENT) if saved.exists() else None
    assert_profile(api, ws)                                       # never write with another account's IDs
    if a.reset and a.records:
        reset_records(api, build_families(read_all()), a.records, a.yes)
        return
    if a.reset:
        reset(api, a.yes)
        return
    if not (a.sample or a.first or a.records) and config.ENVIRONMENT != "LIVE":
        raise SystemExit("Full run only for LIVE (config.ENVIRONMENT). Use --sample, --first N or --records in TEST.")
    data = read_all()
    from core import field_map                                     # Step 5 (guide): a missing approved header → STOP
    missing = {f: r["missing"] for f, r in field_map.step5_check(data).items() if r["missing"]}
    if missing and a.allow_missing_headers and config.ENVIRONMENT != "LIVE":
        print("⚠ TEST: Step 5 header check failed — continuing because of --allow-missing-headers:",
              "; ".join(f"{f}: {', '.join(m)}" for f, m in missing.items()))
    elif missing:
        raise SystemExit("Step 5 header check failed — approved fields (tab 6) missing from the export: "
                         + "; ".join(f"{f}: {', '.join(m)}" for f, m in missing.items())
                         + "\nGuide: stop and tell Bilal (re-export with these fields). Nothing was loaded.")
    models = {r: load_model(r) for r in RELS}
    labels = live_labels(api, models)
    if not labels:
        print("Live labels not readable → using the label plan the boards were built from (core/labels.py)")
        labels = {r: plan_labels(m.COLUMNS, data) for r, m in models.items()}
    log = (lambda *x, **k: logbook.log(*x, **k)) if a.yes else (lambda *x, **k: None)
    fams = build_families(data)
    if a.yes:
        for cid in fams.excluded:
            logbook.log("6", "Contacts", cid, "EXCLUDED", "C18: Partner record — not migrated")
    ctx = T.Ctx(models, labels, fams, log)
    if a.records:
        families, orphans = select_records(fams, a.records)
        stage_res = {f.contact_id: stage_map.stage_for_family(f) for f in families}
        feats = {}
    elif a.first:
        families, orphans = first_families(fams, a.first), []
        stage_res = {f.contact_id: stage_map.stage_for_family(f) for f in families}
        feats = {}
    elif a.sample:
        quiet = T.Ctx(models, labels, fams, lambda *x, **k: None)
        families, orphans, feats, stage_res = pick_sample(fams, quiet)
    else:
        families, orphans = list(fams.families.values()), fams.orphans
        stage_res = {cid: stage_map.stage_for_family(f) for cid, f in fams.families.items()}
        feats = {}
    plan = run(api, fams, ctx, models, families, orphans, a.yes)
    coverage(plan, stage_res, feats)


if __name__ == "__main__":
    main()
