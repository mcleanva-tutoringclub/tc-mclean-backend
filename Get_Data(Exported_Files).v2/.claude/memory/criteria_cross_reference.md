# Criteria cross-reference: Final Monday Boards + Field Mapping vs the Guide (read 24 Nov 2026)

**Bilal's handoff (18 Nov):** `migrationCriteria/Handoff_Monday_Build_and_Migration.md` (verbatim, saved 24 Nov).
It quotes the guide's **tab 7** (Legacy lines in guide order + NOT MIGRATED 49 columns), the K4 fallback (tab 9 #6),
the decision log, the 13 yellow-flagged Field Mapping cells and the change logs. Use it with the guide.
Key points from it:
- The alignment chain is Field Mapping (decisions) → Final Boards (design) → Guide (execution). A change must go to all three.
- Tab 7 → `core/legacy_spec.py` now follows the guide order. 3 lines that exist only in the Final Boards are kept as
  PENDING (Contacts Pipeline Stage/Status line, Pipeline Tags line, Reason Student Left).
- K4 fallback (tab 9 #6): if Monday blocks a Connect Boards column to the subitems board → skip 'Leads Student Row',
  make the 6 Pre-Enrollment Evaluation columns + 'Preferred Location' NORMAL columns on the Student Database and copy
  the values; tell Bilal.
- C23 was removed: no subitems from Web Inquiry data (346 families without a Students row get no subitems).
- Note separators: the developer re-adds them with ONE separator in all 3 files (e.g. exactly 23 dashes).
- Graduation Year: the handoff says "rule to confirm, stays blank until confirmed", but the final guide B2 #9 says copy
  'Graduation Year (Please select June 1)' → open question.
- Working style: messages to the client are signed **Bilal Raza**, soft and non-directive. Never mention column
  grouping to the client. Say "Actual", never "Official". Report exact changed cells when editing workbooks. Never edit
  the Field Mapping sheet unless asked (flag cells Light Yellow 1, FFFFD966).
- Values come from the Ontraport exports, never from values already in Monday items.

Priority: the **Developer Migration Guide** wins. The Final Boards (F0–F6) and the Field Mapping
(client threads) explain WHY, and fill the gaps where the guide points to the missing tabs 6 and 7.

## What each file is
- **F0 Overview:** architecture, global rules, change log (11/13, 11/17, 11/18), items for Michelle, build-team notes.
- **F1–F5:** one row per Monday column, the same columns and order as guide B1–B5 (F groups some rows,
  e.g. 'Start Date 2 … Start Date 7'). Each tab ends with **LEGACY NOTE**, **NOT MIGRATED** and **BOARD NOTES**.
  → Copied into `Data_Migration/legacy_note_spec.md` (this replaces guide tab 7).
- **F6 Field Coverage Index:** all **744 approved Ontraport fields** (Contacts 152 / Pipelines 132 / Students 460)
  → board, Monday column, treatment. Read by `core/field_map.py` (this replaces guide tab 6 for the Step 5 header check;
  F6 headers are repaired with C2 because 8 consent headers there still have 'â€™').
  Verified 24 Nov: our Step 3 data has all 744 fields; 16 Historical Consents fields found.
- **Field Mapping 1–3 (Contacts/Pipelines/Students → Monday):** the per-field Keep/Merge/Discard discussion with
  Michelle (client decisions + Proto replies, Oct–Nov). The outcomes are in F1–F6 and the guide.
  Not read row by row in full (≈440 KB); consult it for the reasoning on a specific field.
- **4. New Fields:** Account ID, Student ID, Stage groups, Next Touch, Aged/Dead Date, Days formulas, links/mirrors,
  Age, Watchlist (Priority Student + High Priority), Director, Google Drive, the Test Scores / College Planning boards, Enrolled Students.
- **5/6 New Board Test Scores / College Planning:** the earlier board drafts (finalised as F4/F5).
- **7. Open Questions (DOTHISFIRST):** 17 client decisions, summarised below.

## Client decisions that matter for the scripts (Open Questions)
- #1 Orphans: automated matching where possible, the rest → 'Needs Review' group. Proto traced 19 of 25
  orphan pipelines (by phone/email) and F1b says 5 former students may be matched via the MCL, 3 test records dropped.
  ⚠ The final guide C19 sends ALL orphans (family number 0 / unknown) to Needs Review → follow the guide; ask Bilal
  whether those manual matches should be applied (e.g. in cleaning) before migration.
- #2 Family Database membership = any student ever enrolled; Family Status Active if any Current Student, else Inactive (B3 #3).
- #3/#4 Legacy numbers: 'Lead Number'/'MCL Lead Number' = MCL 'No.'; 'ST.'/'Student Number' = MCL student number.
  Disagreeing lead numbers: Arya Hatami 1881, McKenna Nichols 1936, Owen Singer 1685, Lauren Gurch 1860 (the smaller,
  matches B1 #142); Olmos: Sergio 2546, Emilio 2547.
- #6 'Date & Time Completed' → Enrolled Date (Closed - Won) or Dead Date (Closed - Lost), never overwrite (B1 #21/#22).
- #7 2 Partner contacts (Charlotte Simons, William Brubaker) excluded (C18).
- #8 3rd/4th contacts → 'Other Family Members / Additional Caregivers' (10 + 1 families) (B1 #82).
- #9 Small question fields merged into notes columns with their question label (B1 #109, #127).
- #10/#17 Enrollment periods 2–7 kept, 8–10 dropped; all test/college slots kept; ACT Essay dropped.
- #11 TLC = 'Tender Loving Care' check-in meetings → subitem Legacy Note (3 students).
- #12 Desired Start = one multi-select dropdown (B1b #10).
- #13 Mirrors: data lives once; Student DB guardian mirrors locked (column permissions).
- #14 Account/Student IDs numbered oldest → newest (C14).
- #15 MCL notes → Updates with '[MCL import]' (C16 notes table row 2).
- #16 Legacy Note column approved (some fields later got their own columns, e.g. Work Phone Ext, YTS, Other Staff Attending).

## Global rules from F0 that are CLEANING items (handoff §9 — intentionally NOT in the guide)
Per `Handoff_Monday_Build_and_Migration.md` §9, these F0 items belong to the separate **data cleaning** process
(Michelle hasn't approved the 4 cleaning files yet). The guide leaves them out on purpose. **In TEST they appear as-is**;
cleaning covers them before LIVE:
- test / training records ('Ritch Test'), empty / bot web leads, duplicate households
- splitting URL-encoded names
- clearing form-prefill tokens [add2] [zip] [lastname2] [sms2] → Data_Cleaning Stage 4 stays FLAG-ONLY for TEST
- 39 wrong '+61' phone prefixes
- Philippines test records
- 13 contacts with dropdown IDs from the wrong list; 26 students with shifted Grade/School/District rows
- emails trimmed / lower-cased (as a cleaning step; B1 still says trim + lower-case emails on load)
- Naumoff / Johnson unticked items
Dropdown labels from API metadata (F0) don't apply: the developer works from the exports only.
- **Notes:** one Update per note, header '[DD Mon YYYY · Author · Type]'; dates elsewhere MM/DD/YY (account setting).
- **Re-export:** must include 'Contact Tags' and 'Application 1–10' (F0 'For the build team'; F5). In our current data,
  Application 1–10 is not among the 744 approved fields (F6 has none). B5 Admission Type 1–10 reads 'Application n':
  ⚠ check whether our raw Students export has them filled; they were 0 filled on 24 Nov.

## Final Boards versions
v3 (11/13) + updates 11/17 (Family Status home = Family Database; Partner stage; 60-day aged rule at migration)
+ 11/18 (removed Student(s) Name / Student Stage(s) / Grade(s) from Leads; Evaluation Date(s) is a normal date column).
