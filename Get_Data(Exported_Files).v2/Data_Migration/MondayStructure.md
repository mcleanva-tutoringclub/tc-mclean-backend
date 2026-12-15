# Monday Structure — the 5 boards (from the Developer Migration Guide)

The full column list for each board (exact names, types, labels, rules, views and ID slots) is in
that board's `model.py`, which is generated from the guide B tabs. This page is the overview.

| Board (exact name) | Guide tab | Model file | 1 item = | Columns | Groups | Views |
|---|---|---|---|---|---|---|
| Leads Pipeline | B1 | `Leads_Pipeline/model.py` | 1 family (Contacts row, except 2 Partners) + orphan 'Family unknown' items | 145 | 15 Stage labels | 10 |
| ↳ Subitems | B1b | `Leads_Pipeline/model_subitems.py` | 1 student (every Students row) | 20 | — | (Leads views) |
| Student Database | B2 | `Student_Database/model.py` | student ever enrolled | 133 | Active · Paused · Inactive · Graduate | 8 |
| Family Database | B3 | `Family_Database/model.py` | family with ≥1 Student Database item | 53 | Active · Paused · Inactive · Refunded · Do Not Pursue | 5 |
| Test Scores | B4 | `Test_Scores/model.py` | student with any test value | 177 | Students | 4 |
| College Planning | B5 | `College_Planning/model.py` | student with any college value | 61 | Students | 4 |

## Links (Connect Boards, guide tab 5)
```
Leads Pipeline ⇄ Family Database ⇄ Student Database ⇄ Test Scores / College Planning
Student Database → Leads Pipeline (one-way)      Student Database ⇄ Leads subitem
```
| Pair | Written on | Column (writes) | Other side (Monday fills) |
|---|---|---|---|
| K1 | Family Database | 'Leads Pipeline' | Leads 'Family Database' |
| K2 | Student Database | 'Family Database' | Family 'Students Database' |
| K3 | Student Database | 'Leads Pipeline' | — (one-way) |
| K4 | Student Database | 'Leads Student Row' | subitem 'Student Database' |
| K5 | Test Scores | 'Student' | Student DB 'Test Scores' |
| K6 | College Planning | 'Student' | Student DB 'College Planning' |

Facts live on ONE board; other boards show them with Mirror columns (set up only, never written).

## IDs to fill (after the boards exist — guide Step 4)
In each `model.py`: `board_id`, every group ID, every view ID, every `column_id`.
Check what's missing with `python Data_Migration/tools/check_ids.py`.
