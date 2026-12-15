"""Offline staging of EVERY record (no Monday call) — the rev 9 rule checks before a load.

    python Data_Migration/tools/stage_all.py

Runs the same transform code the loader uses (core/transform.py) on all families, orphans and students, with the
label plan the boards were built from (core/labels.py), and writes to output/staging_check/:
    staging_summary.md        counts per board, issues per type, checks 18–21, Step 5 header check
    staging_issues.csv        every issue the run would log (same columns as migration_log.csv)
    student_stage_c23.csv     subitem Student Stage per student + the C23 row that decided it (check 18)
    percentiles_c24.csv       every Composite Percentile value that was not a plain number (check 19)
Nothing is written to Monday and migration_log.csv is not touched.
"""
import csv
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import config                                                       # noqa: E402
from core import field_map, rules, stage_map, transform as T        # noqa: E402
from core.families import Family, build_families                    # noqa: E402
from core.labels import plan_labels                                 # noqa: E402
from core.logbook import LOG_FIELDS                                 # noqa: E402
from core.readers import read_all                                   # noqa: E402
from tools.monday_setup import load_model                           # noqa: E402

OUT = config.OUTPUT_DIR / "staging_check"
RELS = ["Leads_Pipeline/model.py", "Leads_Pipeline/model_subitems.py", "Student_Database/model.py",
        "Family_Database/model.py", "Test_Scores/model.py", "College_Planning/model.py"]
ENROLLED = T.ENROLLED


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    data = read_all()
    models = {r: load_model(r) for r in RELS}
    labels = {r: plan_labels(m.COLUMNS, data) for r, m in models.items()}
    issues = []

    def log(step, file, oid, issue_type, detail="", field="", value="", monday_item_id=""):
        issues.append({"timestamp": "", "step": step, "file": file, "ontraport_id": oid, "monday_item_id": "",
                       "field": field, "value": value, "issue_type": issue_type, "detail": detail})

    fams = build_families(data)
    ctx = T.Ctx(models, labels, fams, log)
    count = Counter()
    stages, pct = [], []
    errors = []

    def students(fam, kind):
        for s in fam.students:
            sid = s["ID"]
            sub = T.build_subitem(ctx, s, fam.pipelines, fam.contact if kind == "family" else None)
            count["Leads Pipeline — Subitems"] += 1
            ps, pst = stage_map.family_pipeline_stage(fam if kind == "family" else None)
            stage, row, fb = stage_map.student_stage(T.v(s, "Student Status"), ps, pst)
            stages.append({"student_id": sid, "family": fam.contact_id or "", "student_status": T.v(s, "Student Status"),
                           "pipeline_stage": ps, "pipeline_status": pst, "student_stage": sub.values["Student Stage"],
                           "c23_row": row, "stage_fallback": "yes" if fb else ""})
            sd = T.build_student_db(ctx, s, fam.contact)
            if T.v(s, "Student Status") in ENROLLED:
                count["Student Database"] += 1
            else:
                sub.rule_lines += T.c20_lines(ctx, sd)
            if T.has_test_data(ctx, s):
                ts = T.build_test_scores(ctx, s)
                count["Test Scores"] += 1
                for c in models["Test_Scores/model.py"].COLUMNS:
                    if c["name"].startswith("Composite Percentile"):
                        raw = T.v(s, c["source"].split(" (")[0])
                        if raw and not raw.replace(".", "", 1).isdigit():
                            pct.append({"student_id": sid, "column": c["name"], "export_text": raw,
                                        "loaded_number": ts.values.get(c["name"]) or "",
                                        "notes_column": c["name"].replace("Composite Percentile", "Notes", 1),
                                        "notes_value": ts.values.get(c["name"].replace("Composite Percentile", "Notes", 1)) or ""})
            if T.has_college_data(s):
                T.build_college(ctx, s)
                count["College Planning"] += 1
            return_sd = sd if T.v(s, "Student Status") in ENROLLED else None
            yield return_sd

    for fam in fams.families.values():
        try:
            st = T.build_leads(ctx, "family", fam)
            count["Leads Pipeline"] += 1
            sds = [x for x in students(fam, "family") if x]
            if sds:
                T.build_family_db(ctx, fam, st)
                count["Family Database"] += 1
        except Exception as e:                                     # noqa: BLE001 — report, never stop
            errors.append(f"family {fam.contact_id}: {type(e).__name__}: {e}")
    for o in fams.orphans:
        try:
            T.build_leads(ctx, "orphan", o)
            count["Leads Pipeline"] += 1
            fam = Family(None, {}, [o.row] if o.file == "Pipelines" else [], [o.row] if o.file == "Students" else [])
            list(students(fam, "orphan"))
        except Exception as e:                                     # noqa: BLE001
            errors.append(f"orphan {o.file}:{o.record_id}: {type(e).__name__}: {e}")

    def write(name, rows, fields):
        with open(OUT / name, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)

    write("staging_issues.csv", issues, LOG_FIELDS)
    write("student_stage_c23.csv", stages, list(stages[0]) if stages else ["student_id"])
    write("percentiles_c24.csv", pct, ["student_id", "column", "export_text", "loaded_number", "notes_column",
                                       "notes_value"])

    step5 = field_map.step5_check(data)
    by_type = Counter(i["issue_type"] for i in issues)
    by_field = Counter((i["issue_type"], i["field"]) for i in issues)
    st_count = Counter(r["student_stage"] for r in stages)
    row_count = Counter(r["c23_row"] for r in stages)
    nm = [i for i in issues if "NOT MIGRATED" in i["detail"]]
    lines = ["# Offline staging check (guide rev 9) — no Monday writes", "",
             f"Run: {config.MIGRATION_DATE} · data: Contacts {len(data['Contacts'])} · Pipelines {len(data['Pipelines'])}"
             f" · Students {len(data['Students'])}", "",
             "## Items per board", "", "| Board | Items |", "|---|---|"]
    lines += [f"| {b} | {n} |" for b, n in count.items()]
    lines += ["", "## Code errors", ""] + ([f"- {e}" for e in errors[:50]] or ["None — every record staged."])
    lines += ["", "## Step 5 header check (tab 6 approved fields vs our export)", ""]
    for file, r in step5.items():
        lines.append(f"- **{file}**: {r['rows']} rows · missing {len(r['missing'])}"
                     + (f" ({', '.join(r['missing'])})" if r["missing"] else "") + f" · duplicate IDs {len(r['duplicate_ids'])}")
    lines += ["", "## Issues the load would log", "", "| Issue type | Count |", "|---|---|"]
    lines += [f"| {k} | {n} |" for k, n in by_type.most_common()]
    lines += ["", "Top fields:", "", "| Issue | Field | Count |", "|---|---|---|"]
    lines += [f"| {k[0]} | {k[1]} | {n} |" for k, n in by_field.most_common(40)]
    lines += ["", "## Check 18 — subitem Student Stage (C23)", "", "| Student Stage | Students |", "|---|---|"]
    lines += [f"| {k} | {n} |" for k, n in st_count.most_common()]
    lines += ["", "| C23 row | Students |", "|---|---|"] + [f"| {k} | {n} |" for k, n in sorted(row_count.items())]
    lines += [f"", f"STAGE_FALLBACK (rows 12–14): {by_type.get('STAGE_FALLBACK', 0)} — each one is in staging_issues.csv."]
    lines += ["", "## Check 19 — percentiles (C24)", "",
              f"{len(pct)} percentile value(s) were not a plain number; see percentiles_c24.csv."]
    lines += ["", "## Check 20 — tab 7 NOT MIGRATED columns that hold a value", "",
              f"{len(nm)} value(s) → Legacy Note + UNKNOWN_VALUE."]
    lines += [f"- {i['file']} {i['ontraport_id']}: {i['field']} = {i['value'][:80]}" for i in nm[:40]]
    lines += ["", "## Check 21 — C25 pre-check", "",
              f"{sum(1 for i in issues if i['issue_type'] == 'INVALID_FORMAT')} INVALID_FORMAT at staging; the loader "
              "also leaves out any email/link that fails the pre-check and writes it to the Legacy Note."]
    (OUT / "staging_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:40]))
    print(f"\n→ {OUT}")


if __name__ == "__main__":
    main()
