# TC McLean: Summary of the 18–24 Nov 2026 chat (Developer Guide fixes and Monday views)

**For:** Bilal Raza (Team Lead, Proto)
**Scope:** Ontraport → Monday.com migration. Data merging, building the Monday boards, migration.
**Builds on:** `claude/Handoff_Monday_Build_and_Migration.md` (read that first; this note only adds what changed).

---

## 1. Files in play

- **New full Ontraport exports.** All columns, notes included, not yet de-duplicated:
  - `All_Contacts_with_Notes_for_Migration_Testing.csv`
  - `All_Pipelines_…csv`
  - `All_Students_…csv`
- **Older approved-column files** (October, de-duplicated): 2,434 / 1,518 / 2,377 rows.
- **Client's reference list:** `All and Required Ontraport Fields…xlsx` (client's original list of wanted columns + de-duplication criteria tab).
- **Field Mapping** (client decisions): unchanged in this chat.
- **Final Monday Boards v3:** 3 cells updated on 24 Nov.
- **Developer Migration Guide:** many changes on 24 Nov; it is now the final version for the developer.

**Developer workflow** (Bilal):
1. Filter the new full exports down to the approved columns.
2. Merge the notes columns as before.
3. Re-run the duplicate removal.
4. Follow the Developer Guide.

---

## 2. Findings on the new exports

**They still contain duplicates.** Duplicate removal must be re-run:

| File | Rows | Unique IDs |
|---|---|---|
| Contacts | 2,739 | 2,470 |
| Pipelines | 1,954 | 1,546 |
| Students | 2,732 | 2,402 |

**The client's reference list is not a safe filter on its own.** Filtering on it would drop columns that are needed:
- Contacts 'Contact Tags'.
- Students 'Application 1–10'. The list says 'Admission Type 1–10', which does not exist as a column.
- 'Value 1–5' (the list calls them 'Scholarship Value 1–5').
- 'Family goals' (the list has the long goals question instead).
- Contacts notes columns.

The safest filter is the header list in **Guide tab 6**.

**Consent and photo checkbox headers.** In the new export these use curly apostrophes (’). The old file had garbled ones (â€™). The Guide now uses the new form.

**New columns are now present.** The new exports already contain Contact Tags and Application 1–10, so the TEST load fills them (Guide tab 9 updated).

---

## 3. Test Scores and College Planning: who gets a record

- **Agreed with Michelle earlier:** one record per student on each board, linked to the student (Open Questions row 6; tabs 5/6, rows 4–5).
- **Never explicitly asked:** whether every student gets a record. Proto's design is "only students with data":
  - Test Scores: 13 students (10 enrolled).
  - College Planning: 46 students (32 enrolled; 45 by a strict count).
- **How a new record is created after go-live:** staff use "Create new item" from the student's 'Test Scores' / 'College Planning' link column. Nothing is created automatically.
- **Drafted comments for Michelle** in Final Boards F4 N5 and F5 N5. They ask whether only certain students need these records, or every student. *Not confirmed whether they have been posted or answered.*
- **Pending Final Boards wording:**
  - F5 H5 "about 25" → 46.
  - F4 H5 "created automatically when a score is entered" is inaccurate. Reword after Michelle answers.
- **Students who never enrolled but have data (3 test + 13 college):** they get records without a student link (log NO_STUDENT_DB).

---

## 4. Developer Guide: exact column names (fixed 24 Nov)

**C7 join rule.** Pipelines and Students have no 'Contact ID' column.
- Record IDs: Contacts 'Contact ID', Pipelines 'ID', Students 'ID'. Never match on 'Unique ID'.
- New term **FAMILY NUMBER** = the number before ':' in 'Primary Contact'. Applied everywhere: Steps, C14, C18, C19, LOAD K1–K6, crosswalk, B1b, B2, B3, tab 8.

**Orphans.** Orphan pipelines have no name in the export. They are now named 'Family unknown – Pipeline <ID>'. Orphan students are named 'Family unknown – <First Last>'.

**Test Scores latest/best.** Each column is now listed by its exact name. The ACT attempt 1 date header has no space after the dash: **'TEST DATE -Ac.ACT 1'**. PSAT date headers are 'Test Date - …'.

**Stage map.** Every condition now names its file and the exact column (for example 'Pipeline Status', not 'Status'). All 14 stage/status values were checked against the data.

**Shortened names replaced with exact headers:** Desired Start Automation, Who else attended…, Best time to call, TLC, ACT Essay, Aged Date sources, Preferred Communication.

**Small rules added:**
- An Actual test attempt counts only if its composite is above 0.
- 'Family unknown' items sort after the others with the same date when Account IDs are assigned.

---

## 5. Views (added to the Guide 24 Nov)

**Where they are in the Guide:**
- Column J "View(s)" on every B-tab row lists the views that show that column. Values come from Final Boards "Visible in".
- A **VIEWS** block at the bottom of each B tab gives the order, the default view, the filter and the sort.

**Leads Pipeline**
1. **Active Pipeline** (default, renamed Main Table). Filter: Stage ≠ Partner. Sort: Aged Date, newest first. This gives the Aged Prospect group its order.
2. **Follow-ups Due.** Filter: Next Steps Date ≤ today, not Partner. Sort: oldest first.
3. **Evaluations without Results Meeting.** Filter: Stage = Evaluation Completed – Results Meeting Not Yet Scheduled.
4. **Emergency Info.** The full block of 11 columns.
5. **Sales Details.**
6. **Web Inquiries.**
7. **Source Review.** Filter: Source contains 'Previous Client / Sibling of Current Student' or 'Sibling of Current / Past Student' (≈103 families). Shows Legacy Contact ID.
8. **Needs Review.**
9. **Partners** (new). The only view that shows partners.
10. **Legacy Info.**

**Student Database**
1. **All Students** (default).
2. **Active Students.**
3. **Watchlist** (new). Filter: Watchlist = Yes. Promised in New Fields row 10.
4. **Health & Learning.**
5. **Enrollment History.**
6. **Test Prep.** Now includes Graduation Year.
7. **College Planning.**
8. **Legacy Info.**

**Family Database**
1. **All Families** (default).
2. **Active Families.**
3. **Acknowledgements.** Sorted by status.
4. **Emergency Info.**
5. **Legacy Info.**

**Test Scores:** All Tests (default) · SAT · ACT · PSAT.

**College Planning:** All (default) · Colleges Applied To · College Offers · Scholarship Offers.

**Subitems:** shown in the Leads views. The subitem Legacy Note appears only in the Legacy Info view.

---

## 6. Other completeness fixes (24 Nov)

- **Formulas:** B2 Number of Enrollments / Total Days Enrolled are now written out in full (no "…").
- **Step 5:** stops if any 'Contact ID' or 'ID' repeats (duplicate removal not run). Columns not in tab 6 are ignored.
- **Locked mirrors:** B2 has exact column-permission steps (Open Question #13).
- **Column descriptions:** Lead Temperature and Engagement Status get Michelle's SOP definitions.
- **Setup details:** status label colours = Monday defaults; TEST workspace name 'TC McLean – TEST'; tab 9 now asks for the LIVE workspace name.
- **B3 Account ID:** source added.
- **Tab 8:** new check 17 (views).

**Final Boards v3:** cells F1 D203 (Partners), F2 D142 (Watchlist) and F3 D49 (Emergency Info; All Families as default) aligned with the Guide.

---

## 7. Still open

1. Michelle's answer on Test Scores / College Planning records (F4/F5 N5). Then update F4 H5 and F5 H5.
2. Duplicate removal on the new exports, plus final column filtering (use tab 6 headers).
3. Data cleaning: separate process. Michelle has not approved the 4 cleaning files. Must be done before LIVE.
4. Monday users (Michelle, Michael; Success Coaches as guests). People columns stay empty in TEST.
5. Harrison's school list; Google Drive folder list; Monday admin access + API token + LIVE workspace name.
6. K4 (subitem link) may be blocked by Monday. Fallback is in Guide tab 9 #6.
7. Michelle's sign-off on the TEST boards before LIVE.