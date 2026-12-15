"""Stage report — the C17 Stage (= Leads board group) of EVERY Leads item, with the row that decided it.

    python Data_Migration/tools/stage_report.py      → output/stage_report.csv + a summary

Use it to review the grouping before loading. One row per Leads item (families + 'Family unknown' orphans):
Account ID, item, Stage, deciding C17 row, whether row 19 (Aged Prospect) applied, Aged Date, last activity,
and the values that were used (latest pipeline Stage/Status + the pipeline they came from, Contacts values).
"""
import csv
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import config                                                       # noqa: E402
from core import ids, stage_map                                     # noqa: E402
from core.families import build_families                            # noqa: E402
from core.readers import read_all                                   # noqa: E402

OUT = config.OUTPUT_DIR / "stage_report.csv"
FIELDS = ["account_id", "item", "kind", "ontraport_id", "stage", "c17_row", "row19_aged", "aged_date",
          "stage_before_row19", "last_activity", "pipeline_stage", "pipeline_stage_from", "pipeline_status",
          "pipeline_status_from", "contacts_pipeline_stage", "contacts_pipeline_status", "sales_stage",
          "family_status", "evaluation_date", "n_pipelines", "n_students"]


def main():
    fams = build_families(read_all())
    account, _created = ids.account_ids(fams)
    rows = []
    for cid, fam in fams.families.items():
        r = stage_map.stage_for_family(fam)
        d = r.detail
        rows.append({"account_id": account[cid], "item": fam.contact.get("Name", ""), "kind": "family",
                     "ontraport_id": cid, "stage": r.stage, "c17_row": r.row, "row19_aged": "yes" if r.row19 else "",
                     "aged_date": r.aged_date or "", "stage_before_row19": d.get("stage_before_row19", ""),
                     "last_activity": d.get("last_activity", ""), "n_pipelines": len(fam.pipelines),
                     "n_students": len(fam.students),
                     **{k: d.get(k, "") for k in FIELDS if k in d and k not in ("last_activity",)}})
    for o in fams.orphans:
        r = stage_map.stage_for_orphan()
        rows.append({"account_id": account[f"{o.file}:{o.record_id}"], "item": o.item_name, "kind": f"orphan {o.file}",
                     "ontraport_id": o.record_id, "stage": r.stage, "c17_row": 1})
    rows.sort(key=lambda x: x["account_id"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows([{k: x.get(k, "") for k in FIELDS} for x in rows])
    print(f"{len(rows)} Leads items → {OUT}")
    print("Stage (group) counts:")
    for stage, n in Counter(x["stage"] for x in rows).most_common():
        print(f"  {stage:<58} {n}")
    print("Decided by C17 row:", dict(sorted(Counter(int(x["c17_row"]) for x in rows).items())),
          "| row 19 applied:", sum(1 for x in rows if x.get("row19_aged")))


if __name__ == "__main__":
    main()
