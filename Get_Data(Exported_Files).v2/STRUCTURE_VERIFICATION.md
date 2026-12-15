# Structure verification — Monday boards vs Developer Migration Guide

Generated 2026-12-11 20:11 by `Data_Migration/tests/structure_verification.py` (read-only GraphQL, no changes in Monday).  
Source of truth: [Data_Migration/Updated_MigrationCriteria/TC_McLean_Developer_Migration_Guide](Data_Migration/Updated_MigrationCriteria/TC_McLean_Developer_Migration_Guide) — tabs B1 / B1b / B2 / B3 / B4 / B5 (one row = one Monday column, left → right), tab 5 links K1–K6, each tab's BOARD SETUP (groups, views).  
Account / workspace: the one in `.env` (workspace from monday_workspace.json), boards found through the board ids in each `model.py`.

**Result: ❌ 5 problems to fix.**

## 1. Summary per board

| Board | Guide columns | Monday columns | Columns | Order | Type | Labels | Link | Mirror | Formula | Description | Groups | Views | Result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Leads Pipeline | 145 | 145 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ 1 (16/15) | ✅ (10/10) | ❌ |
| Leads Pipeline — Subitems | 20 | 20 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | n/a | n/a | ✅ |
| Student Database | 133 | 133 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ 1 (5/4) | ✅ (9/9) | ❌ |
| Family Database | 52 | 52 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ 1 (6/5) | ✅ (6/6) | ❌ |
| Test Scores | 156 | 156 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ 1 (2/1) | ✅ (4/4) | ❌ |
| College Planning | 61 | 61 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ 1 (2/1) | ✅ (5/5) | ❌ |

What was compared, per column kind (HOW, guide column 4):

| HOW | What is checked in Monday | Columns |
|---|---|---|
| CALCULATE | exists · name · place · type | 21 |
| COPY | exists · exact name · place · type · description | 287 |
| EMPTY | exists · name · place · type · labels | 25 |
| FORMULA | formula text == guide formula | 6 |
| GENERATE | exists · name · place · type | 2 |
| LEGACY NOTE | exists · name · place · type | 3 |
| LINK | Connect Boards → guide board (K1–K6), two-way partner / one-way | 11 |
| MAP | + labels exact, same order, one/several choices | 85 |
| MERGE | + labels (Status / Dropdown) | 42 |
| MIRROR | through the guide link, shows the guide column of the linked board | 84 |
| — | exists · name · place · type | 1 |

## 2. What to fix

### Leads Pipeline — ❌ 1 problems, 0 warnings

**GROUPS** — Create / rename / reorder groups to the guide list; delete leftover default groups once empty.

- ❌ extra group 'Group Title' — not in the guide (delete it once it is empty)

### Student Database — ❌ 1 problems, 0 warnings

**GROUPS** — Create / rename / reorder groups to the guide list; delete leftover default groups once empty.

- ❌ extra group 'Group Title' — not in the guide (delete it once it is empty)

### Family Database — ❌ 1 problems, 0 warnings

**GROUPS** — Create / rename / reorder groups to the guide list; delete leftover default groups once empty.

- ❌ extra group 'Group Title' — not in the guide (delete it once it is empty)

### Test Scores — ❌ 1 problems, 0 warnings

**GROUPS** — Create / rename / reorder groups to the guide list; delete leftover default groups once empty.

- ❌ extra group 'Group Title' — not in the guide (delete it once it is empty)

### College Planning — ❌ 1 problems, 0 warnings

**GROUPS** — Create / rename / reorder groups to the guide list; delete leftover default groups once empty.

- ❌ extra group 'Group Title' — not in the guide (delete it once it is empty)

## 3. Column order — guide # ↔ Monday place, every column

Place = position among the board's columns in Monday (1 = item name). ✅ = right place, type, labels, link / mirror / formula and description; ❌ = see Problems.

<details><summary><b>Leads Pipeline</b> — 145/145 columns OK</summary>

| # | Column (guide) | Type | HOW | Monday place | ✓ | Problems / note |
|---|---|---|---|---|---|---|
| 1 | Item Name (Guardian Name) | Item name | COPY | 1 | ✅ |  |
| 2 | Account ID | Text | GENERATE | 2 | ✅ |  |
| 3 | Family Status | Mirror | MIRROR | 3 | ✅ | Family Database → Family Database.Family Status |
| 4 | Enrolled Students | Numbers | CALCULATE | 4 | ✅ |  |
| 5 | Stage | Status | MERGE | 5 | ✅ |  |
| 6 | Evaluation Type | Dropdown | CALCULATE | 6 | ✅ |  |
| 7 | Lead Temperature | Status | MAP | 7 | ✅ |  |
| 8 | Engagement Status | Status | MAP | 8 | ✅ |  |
| 9 | Director | People | MAP | 9 | ✅ |  |
| 10 | Director (Legacy) | Text | COPY | 10 | ✅ |  |
| 11 | Inquiry Owner | People | MAP | 11 | ✅ |  |
| 12 | Inquiry Owner (Legacy) | Text | COPY | 12 | ✅ |  |
| 13 | Form Fill Initials | Dropdown | MERGE | 13 | ✅ |  |
| 14 | Next Touch Type | Status | EMPTY | 14 | ✅ |  |
| 15 | Next Touch Date | Date | MERGE | 15 | ✅ |  |
| 16 | Lead Created Date | Date | CALCULATE | 16 | ✅ |  |
| 17 | Inquiry Date | Date | CALCULATE | 17 | ✅ |  |
| 18 | Evaluation Date(s) | Date | CALCULATE | 18 | ✅ |  |
| 19 | Results Mtg Date | Date | COPY | 19 | ✅ |  |
| 20 | Results Mtg Duration | Status | MERGE | 20 | ✅ |  |
| 21 | Enrolled Date (Family) | Date | MERGE | 21 | ✅ |  |
| 22 | Dead Date | Date | MERGE | 22 | ✅ |  |
| 23 | Aged Date | Date | CALCULATE | 23 | ✅ |  |
| 24 | Last Touch Type | Status | EMPTY | 24 | ✅ |  |
| 25 | Last Touch Date | Date | CALCULATE | 25 | ✅ |  |
| 26 | Days: Lead → Inquiry | Formula | FORMULA | 26 | ✅ |  |
| 27 | Days: Inquiry → Evaluation | Formula | FORMULA | 27 | ✅ |  |
| 28 | Days: Lead → Enrolled | Formula | FORMULA | 28 | ✅ |  |
| 29 | Inquiry Method | Status | MERGE | 29 | ✅ |  |
| 30 | Source - How did you first hear about us? | Dropdown | MERGE | 30 | ✅ |  |
| 31 | Source - Other Detail | Text | MERGE | 31 | ✅ |  |
| 32 | Source Details | Text | MERGE | 32 | ✅ |  |
| 33 | Referred By | Text | MERGE | 33 | ✅ |  |
| 34 | Source (Family Form) | Dropdown | MERGE | 34 | ✅ |  |
| 35 | Primary Role | Status | MAP | 35 | ✅ |  |
| 36 | Primary Gender | Status | MAP | 36 | ✅ |  |
| 37 | Primary First Name | Text | COPY | 37 | ✅ |  |
| 38 | Primary Last Name | Text | COPY | 38 | ✅ |  |
| 39 | Primary Preferred Name / Phonetic | Text | COPY | 39 | ✅ |  |
| 40 | Primary Email | Email | COPY | 40 | ✅ |  |
| 41 | Primary Email Opt-In | Status | MAP | 41 | ✅ |  |
| 42 | Primary Email 2 | Email | COPY | 42 | ✅ |  |
| 43 | Newsletter Email | Status | EMPTY | 43 | ✅ |  |
| 44 | Primary Mobile Phone | Phone | COPY | 44 | ✅ |  |
| 45 | Primary SMS Opt-In | Status | MAP | 45 | ✅ |  |
| 46 | Primary Home Phone | Phone | COPY | 46 | ✅ |  |
| 47 | Primary Work Phone | Phone | COPY | 47 | ✅ |  |
| 48 | Primary Work Phone Ext | Text | COPY | 48 | ✅ |  |
| 49 | Primary Employer | Text | COPY | 49 | ✅ |  |
| 50 | Primary Occupation | Text | COPY | 50 | ✅ |  |
| 51 | Primary Address | Text | MERGE | 51 | ✅ |  |
| 52 | Primary City | Text | COPY | 52 | ✅ |  |
| 53 | Primary State | Dropdown | MAP | 53 | ✅ |  |
| 54 | Primary Zipcode | Text | COPY | 54 | ✅ |  |
| 55 | Primary Country | Dropdown | MAP | 55 | ✅ | 1 export labels (allowed, from label_plan.csv) |
| 56 | Primary Birthday | Date | COPY | 56 | ✅ |  |
| 57 | Wedding Anniversary | Date | COPY | 57 | ✅ |  |
| 58 | Secondary Role | Status | MAP | 58 | ✅ |  |
| 59 | Secondary Gender | Status | MAP | 59 | ✅ |  |
| 60 | Secondary First Name | Text | COPY | 60 | ✅ |  |
| 61 | Secondary Last Name | Text | COPY | 61 | ✅ |  |
| 62 | Secondary Preferred Name / Phonetic | Text | COPY | 62 | ✅ |  |
| 63 | Secondary Email | Email | COPY | 63 | ✅ |  |
| 64 | Secondary Email Opt-In | Status | MAP | 64 | ✅ |  |
| 65 | Secondary Email 2 | Email | COPY | 65 | ✅ |  |
| 66 | Secondary Mobile Phone | Phone | COPY | 66 | ✅ |  |
| 67 | Secondary Home Phone | Phone | COPY | 67 | ✅ |  |
| 68 | Secondary Work Phone | Phone | COPY | 68 | ✅ |  |
| 69 | Secondary Work Phone Ext | Text | COPY | 69 | ✅ |  |
| 70 | Secondary Employer | Text | COPY | 70 | ✅ |  |
| 71 | Secondary Occupation | Text | COPY | 71 | ✅ |  |
| 72 | Secondary Address Same as Primary | Checkbox | MAP | 72 | ✅ |  |
| 73 | Secondary Address | Text | MERGE | 73 | ✅ |  |
| 74 | Secondary City | Text | COPY | 74 | ✅ |  |
| 75 | Secondary State | Dropdown | MAP | 75 | ✅ |  |
| 76 | Secondary Zipcode | Text | COPY | 76 | ✅ |  |
| 77 | Secondary Country | Dropdown | MAP | 77 | ✅ | 1 export labels (allowed, from label_plan.csv) |
| 78 | Secondary Birthday | Date | COPY | 78 | ✅ |  |
| 79 | Secondary Contact Deceased | Checkbox | MAP | 79 | ✅ |  |
| 80 | Au Pair / Nanny Name | Text | COPY | 80 | ✅ |  |
| 81 | Au Pair / Nanny Email | Email | COPY | 81 | ✅ |  |
| 82 | Au Pair / Nanny Mobile Phone | Phone | COPY | 82 | ✅ |  |
| 83 | Other Family Members / Additional Caregivers | Long Text | MERGE | 83 | ✅ |  |
| 84 | Emergency Contact Name | Text | COPY | 84 | ✅ |  |
| 85 | Emergency Contact Relationship | Text | COPY | 85 | ✅ |  |
| 86 | Emergency Contact Phone | Phone | COPY | 86 | ✅ |  |
| 87 | Emergency Contact Email | Email | COPY | 87 | ✅ |  |
| 88 | Emergency Contact Address | Text | COPY | 88 | ✅ |  |
| 89 | Doctor | Text | COPY | 89 | ✅ |  |
| 90 | Doctor's Phone | Phone | COPY | 90 | ✅ |  |
| 91 | Medical Care Authorized | Checkbox | MAP | 91 | ✅ |  |
| 92 | Emergency Costs Accepted | Checkbox | MAP | 92 | ✅ |  |
| 93 | Emergency Release Signed Date | Date | COPY | 93 | ✅ |  |
| 94 | Emergency Release Signed By | Text | COPY | 94 | ✅ |  |
| 95 | Weblead Student(s) | Text | COPY | 95 | ✅ |  |
| 96 | Weblead Grade Level(s) | Text | COPY | 96 | ✅ |  |
| 97 | Weblead School(s) | Text | COPY | 97 | ✅ |  |
| 98 | Best Time to Call | Status | MERGE | 98 | ✅ |  |
| 99 | Weblead Student Notes | Long Text | COPY | 99 | ✅ |  |
| 100 | All Decision Makers Present? | Status | MAP | 100 | ✅ |  |
| 101 | Meeting Attendees | Dropdown | MERGE | 101 | ✅ |  |
| 102 | Missing Decision Makers | Dropdown | MERGE | 102 | ✅ |  |
| 103 | Reason Decision Maker(s) Missing | Dropdown | MAP | 103 | ✅ |  |
| 104 | Checked Student's Grades? | Status | MAP | 104 | ✅ |  |
| 105 | Student Present? | Status | MAP | 105 | ✅ |  |
| 106 | Reason Student Missing | Dropdown | EMPTY | 106 | ✅ |  |
| 107 | Meeting Lead | People | MAP | 107 | ✅ |  |
| 108 | Meeting Lead (Legacy) | Text | COPY | 108 | ✅ |  |
| 109 | Other Staff Attending | People | MAP | 109 | ✅ |  |
| 110 | Meeting Notes | Long Text | MERGE | 110 | ✅ |  |
| 111 | Planned Packages | Dropdown | MAP | 111 | ✅ |  |
| 112 | Highest Package Value | Numbers | COPY | 112 | ✅ |  |
| 113 | Highest Planned Hours | Numbers | COPY | 113 | ✅ |  |
| 114 | Packages Recommended | Dropdown | MAP | 114 | ✅ |  |
| 115 | Highest Value Recommended | Numbers | COPY | 115 | ✅ |  |
| 116 | Highest Hours Recommended | Numbers | COPY | 116 | ✅ |  |
| 117 | Lowest Hours Recommended | Numbers | COPY | 117 | ✅ |  |
| 118 | Recommendation Change Reason | Text | COPY | 118 | ✅ |  |
| 119 | Recommended Frequency | Status | MAP | 119 | ✅ |  |
| 120 | Package Purchased | Dropdown | MERGE | 120 | ✅ |  |
| 121 | Purchased Package Value | Numbers | COPY | 121 | ✅ |  |
| 122 | Hours Purchased | Numbers | COPY | 122 | ✅ |  |
| 123 | Finalized Frequency | Status | MAP | 123 | ✅ |  |
| 124 | Financing Lender Denial | Status | MAP | 124 | ✅ |  |
| 125 | Incentive Offered? | Status | MAP | 125 | ✅ |  |
| 126 | Incentive Type | Status | MAP | 126 | ✅ |  |
| 127 | Incentive Closed Sale? | Status | MAP | 127 | ✅ |  |
| 128 | Incentive Notes | Long Text | MERGE | 128 | ✅ |  |
| 129 | Reason Did Not Proceed | Dropdown | MAP | 129 | ✅ |  |
| 130 | Sales Notes | Long Text | COPY | 130 | ✅ |  |
| 131 | Evaluation Price Quoted | Text | MERGE | 131 | ✅ |  |
| 132 | Tuition Price Quoted | Text | MERGE | 132 | ✅ |  |
| 133 | Recommended Next Steps | Long Text | MERGE | 133 | ✅ |  |
| 134 | Google Drive | Link | EMPTY | 134 | ✅ |  |
| 135 | Pipeline Tags | Dropdown | MAP | 135 | ✅ | guide gives no fixed list ('Every distinct tag in the export (4 today).'); Monday has 4 |
| 137 | Legacy Note (Family) | Long Text | LEGACY NOTE | 136 | ✅ |  |
| 138 | Guardian Info & Emergency Release Form (link) (Legacy) | Link | COPY | 137 | ✅ |  |
| 139 | Family Info Form (Prefill) (Legacy) | Link | COPY | 138 | ✅ |  |
| 140 | Legacy Contact ID | Text | COPY | 139 | ✅ |  |
| 141 | Legacy Unique ID | Text | COPY | 140 | ✅ |  |
| 142 | Legacy Pipeline ID(s) | Text | COPY | 141 | ✅ |  |
| 143 | Legacy Lead # | Text | MERGE | 142 | ✅ |  |
| 144 | Legacy Prospect # | Text | COPY | 143 | ✅ |  |
| 145 | Subitems (Students) | Subitems | — | 144 | ✅ |  |
| 146 | Family Database | Connect Boards | LINK | 145 | ✅ | → Family Database (K1, two-way) |

</details>

<details><summary><b>Leads Pipeline — Subitems</b> — 20/20 columns OK</summary>

| # | Column (guide) | Type | HOW | Monday place | ✓ | Problems / note |
|---|---|---|---|---|---|---|
| 1 | Subitem Name (Student) | Item name | COPY | 1 | ✅ |  |
| 2 | Student Stage | Status | MAP | 2 | ✅ |  |
| 3 | Grade Level | Status | MAP | 3 | ✅ |  |
| 4 | School | Dropdown | MAP | 4 | ✅ |  |
| 5 | Student Database | Connect Boards | LINK | 5 | ✅ | → Student Database (K4, two-way) |
| 6 | New Forms Needed | Status | MERGE | 6 | ✅ |  |
| 7 | Student Concerns / Needs | Long Text | COPY | 7 | ✅ |  |
| 8 | Subjects Needed | Text | COPY | 8 | ✅ |  |
| 9 | Potential Recommendations | Text | MERGE | 9 | ✅ |  |
| 10 | Desired Start | Dropdown | MERGE | 10 | ✅ |  |
| 11 | Preferred Location | Status | MERGE | 11 | ✅ |  |
| 12 | Evaluation 1 Type | Status | MAP | 12 | ✅ |  |
| 13 | Evaluation 1 Date | Date | MERGE | 13 | ✅ |  |
| 14 | Evaluation 1 Duration | Status | MERGE | 14 | ✅ |  |
| 15 | Evaluation 2 Type | Status | MAP | 15 | ✅ |  |
| 16 | Evaluation 2 Date | Date | MERGE | 16 | ✅ |  |
| 17 | Evaluation 2 Duration | Status | MERGE | 17 | ✅ |  |
| 18 | Student Status | Mirror | MIRROR | 18 | ✅ | Student Database → Student Database.Status |
| 19 | Enrolled Date | Mirror | MIRROR | 19 | ✅ | Student Database → Student Database.Enrolled Date |
| 20 | Legacy Note (Student) | Long Text | LEGACY NOTE | 20 | ✅ |  |

</details>

<details><summary><b>Student Database</b> — 133/133 columns OK</summary>

| # | Column (guide) | Type | HOW | Monday place | ✓ | Problems / note |
|---|---|---|---|---|---|---|
| 1 | Item Name (Student) | Item name | COPY | 1 | ✅ |  |
| 2 | Preferred Name / Phonetic | Text | COPY | 2 | ✅ |  |
| 3 | First Name | Text | COPY | 3 | ✅ |  |
| 4 | Last Name | Text | COPY | 4 | ✅ |  |
| 5 | Gender | Status | MAP | 5 | ✅ |  |
| 6 | Pronouns | Status | MAP | 6 | ✅ |  |
| 7 | Grade Level | Status | MAP | 7 | ✅ |  |
| 8 | Graduation Year | Date | COPY | 8 | ✅ |  |
| 9 | Birthday | Date | COPY | 9 | ✅ |  |
| 10 | Age | Formula | FORMULA | 10 | ✅ |  |
| 11 | School | Dropdown | MAP | 11 | ✅ |  |
| 12 | School - Other | Text | COPY | 12 | ✅ |  |
| 13 | School District | Dropdown | MAP | 13 | ✅ |  |
| 14 | Student Email | Email | COPY | 14 | ✅ |  |
| 15 | Student Email Opt-In | Status | MAP | 15 | ✅ |  |
| 16 | Student Phone | Phone | COPY | 16 | ✅ |  |
| 17 | Student SMS Opt-In | Status | MAP | 17 | ✅ |  |
| 18 | Photo Permission | Status | MERGE | 18 | ✅ |  |
| 19 | Acknowledgements Status | Mirror | MIRROR | 19 | ✅ | Family Database → Family Database.Acknowledgements Status |
| 20 | Leads Pipeline | Connect Boards | LINK | 20 | ✅ | → Leads Pipeline (K3, one-way) |
| 21 | Primary Mobile Phone | Mirror | MIRROR | 21 | ✅ | Leads Pipeline → Leads Pipeline.Primary Mobile Phone |
| 22 | Primary Email | Mirror | MIRROR | 22 | ✅ | Leads Pipeline → Leads Pipeline.Primary Email |
| 23 | Secondary Contact Deceased | Mirror | MIRROR | 23 | ✅ | Leads Pipeline → Leads Pipeline.Secondary Contact Deceased |
| 24 | Emergency Contact Name | Mirror | MIRROR | 24 | ✅ | Leads Pipeline → Leads Pipeline.Emergency Contact Name |
| 25 | Emergency Contact Phone | Mirror | MIRROR | 25 | ✅ | Leads Pipeline → Leads Pipeline.Emergency Contact Phone |
| 26 | Doctor | Mirror | MIRROR | 26 | ✅ | Leads Pipeline → Leads Pipeline.Doctor |
| 27 | Doctor's Phone | Mirror | MIRROR | 27 | ✅ | Leads Pipeline → Leads Pipeline.Doctor |
| 28 | Google Drive | Mirror | MIRROR | 28 | ✅ | Leads Pipeline → Leads Pipeline.Google Drive |
| 29 | Family Database | Connect Boards | LINK | 29 | ✅ | → Family Database (K2, two-way) |
| 30 | Leads Student Row | Connect Boards | LINK | 30 | ✅ | → Leads Pipeline — Subitems (K4, two-way) |
| 31 | Student ID | Text | GENERATE | 31 | ✅ |  |
| 32 | Account ID | Mirror | MIRROR | 32 | ✅ | Leads Pipeline → Leads Pipeline.Account ID |
| 33 | Status | Status | MAP | 33 | ✅ |  |
| 34 | Family Status | Mirror | MIRROR | 34 | ✅ | Family Database → Family Database.Family Status |
| 35 | Watchlist | Status | MAP | 35 | ✅ |  |
| 36 | Success Coach | Mirror | MIRROR | 36 | ✅ | Family Database → Family Database.Success Coach |
| 37 | Director | Mirror | MIRROR | 37 | ✅ | Family Database → Family Database.Director |
| 38 | Teacher Name | Text | COPY | 38 | ✅ |  |
| 39 | Principal Name | Text | COPY | 39 | ✅ |  |
| 40 | School Phone | Phone | COPY | 40 | ✅ |  |
| 41 | Academic Goal Level | Status | MAP | 41 | ✅ |  |
| 42 | Family Goals for Student | Long Text | COPY | 42 | ✅ |  |
| 43 | Learner Type | Dropdown | MAP | 43 | ✅ |  |
| 44 | Needs Improvement | Dropdown | MAP | 44 | ✅ |  |
| 45 | Self-Motivation | Status | MAP | 45 | ✅ |  |
| 46 | Attitude Towards School | Status | MAP | 46 | ✅ |  |
| 47 | School Concerns | Dropdown | MAP | 47 | ✅ |  |
| 48 | Organizational Session Interest | Status | MAP | 48 | ✅ |  |
| 49 | Estimated Hours to Goal | Text | COPY | 49 | ✅ |  |
| 50 | Goal Level / Target Score | Text | COPY | 50 | ✅ |  |
| 51 | Current Program | Text | COPY | 51 | ✅ |  |
| 52 | Anxiety | Status | MAP | 52 | ✅ |  |
| 53 | Depression | Status | MAP | 53 | ✅ |  |
| 54 | Learning Differences | Dropdown | MAP | 54 | ✅ |  |
| 55 | Learning Differences - Other | Text | COPY | 55 | ✅ |  |
| 56 | IEP / 504 | Status | MAP | 56 | ✅ |  |
| 57 | IEP / 504 Accommodations | Long Text | COPY | 57 | ✅ |  |
| 58 | Extra Time Details | Text | COPY | 58 | ✅ |  |
| 59 | Special Placement | Status | MAP | 59 | ✅ |  |
| 60 | Special Placement Details | Text | COPY | 60 | ✅ |  |
| 61 | Had Psych / Neuro Evaluation | Status | MAP | 61 | ✅ |  |
| 62 | Evaluation When | Text | COPY | 62 | ✅ |  |
| 63 | Evaluation By | Text | COPY | 63 | ✅ |  |
| 64 | Evaluation Reason | Text | COPY | 64 | ✅ |  |
| 65 | Current Health Issues | Text | MERGE | 65 | ✅ |  |
| 66 | Medication | Text | MERGE | 66 | ✅ |  |
| 67 | Allergies | Text | MERGE | 67 | ✅ |  |
| 68 | Vision / Speech / Hearing Issue | Text | MERGE | 68 | ✅ |  |
| 69 | Glasses in Tutoring | Text | MERGE | 69 | ✅ |  |
| 70 | Early Childhood Health Issues | Text | MERGE | 70 | ✅ |  |
| 71 | Pre-Enrollment Evaluation 1 Type | Mirror | MIRROR | 71 | ✅ | Leads Student Row → Leads Pipeline — Subitems.Evaluation 1 Type |
| 72 | Pre-Enrollment Evaluation 1 Date | Mirror | MIRROR | 72 | ✅ | Leads Student Row → Leads Pipeline — Subitems.Evaluation 1 Date |
| 73 | Pre-Enrollment Evaluation 1 Duration | Mirror | MIRROR | 73 | ✅ | Leads Student Row → Leads Pipeline — Subitems.Evaluation 1 Duration |
| 74 | Pre-Enrollment Evaluation 2 Type | Mirror | MIRROR | 74 | ✅ | Leads Student Row → Leads Pipeline — Subitems.Evaluation 2 Type |
| 75 | Pre-Enrollment Evaluation 2 Date | Mirror | MIRROR | 75 | ✅ | Leads Student Row → Leads Pipeline — Subitems.Evaluation 2 Date |
| 76 | Pre-Enrollment Evaluation 2 Duration | Mirror | MIRROR | 76 | ✅ | Leads Student Row → Leads Pipeline — Subitems.Evaluation 2 Duration |
| 77 | Post-Enrollment Evaluations | Long Text | EMPTY | 77 | ✅ |  |
| 78 | Preferred Location | Mirror | MIRROR | 78 | ✅ | Leads Student Row → Leads Pipeline — Subitems.Preferred Location |
| 79 | Enrolled Date | Date | COPY | 79 | ✅ |  |
| 80 | Most Recent Last Day | Date | CALCULATE | 80 | ✅ |  |
| 81 | Most Recent Reason Left | Dropdown | CALCULATE | 81 | ✅ |  |
| 82 | Number of Enrollments | Formula | FORMULA | 82 | ✅ |  |
| 83 | Total Days Enrolled | Formula | FORMULA | 83 | ✅ |  |
| 84 | Start Date 1 | Date | COPY | 84 | ✅ |  |
| 85 | End Date 1 | Date | COPY | 85 | ✅ |  |
| 86 | Reason Left 1 | Dropdown | MERGE | 86 | ✅ |  |
| 87 | Reason Left Notes | Text | COPY | 87 | ✅ |  |
| 88 | Start Date 2 | Date | COPY | 88 | ✅ |  |
| 89 | Start Date 3 | Date | COPY | 89 | ✅ |  |
| 90 | Start Date 4 | Date | COPY | 90 | ✅ |  |
| 91 | Start Date 5 | Date | COPY | 91 | ✅ |  |
| 92 | Start Date 6 | Date | COPY | 92 | ✅ |  |
| 93 | Start Date 7 | Date | COPY | 93 | ✅ |  |
| 94 | End Date 2 | Date | COPY | 94 | ✅ |  |
| 95 | End Date 3 | Date | COPY | 95 | ✅ |  |
| 96 | End Date 4 | Date | COPY | 96 | ✅ |  |
| 97 | End Date 5 | Date | COPY | 97 | ✅ |  |
| 98 | End Date 6 | Date | COPY | 98 | ✅ |  |
| 99 | End Date 7 | Date | COPY | 99 | ✅ |  |
| 100 | Reason Left 2 | Dropdown | MAP | 100 | ✅ |  |
| 101 | Reason Left 3 | Dropdown | MAP | 101 | ✅ |  |
| 102 | Reason Left 4 | Dropdown | MAP | 102 | ✅ |  |
| 103 | Reason Left 5 | Dropdown | MAP | 103 | ✅ |  |
| 104 | Reason Left 6 | Dropdown | MAP | 104 | ✅ |  |
| 105 | Reason Left 7 | Dropdown | MAP | 105 | ✅ |  |
| 106 | Upcoming SAT Date | Date | COPY | 106 | ✅ |  |
| 107 | Upcoming ACT Date | Date | COPY | 107 | ✅ |  |
| 108 | Upcoming PSAT Date | Date | COPY | 108 | ✅ |  |
| 109 | Test Scores | Connect Boards | LINK | 109 | ✅ | → Test Scores (K5, two-way) |
| 110 | Latest SAT Score | Mirror | MIRROR | 110 | ✅ | Test Scores → Test Scores.Latest SAT Score |
| 111 | Latest SAT Date | Mirror | MIRROR | 111 | ✅ | Test Scores → Test Scores.Latest SAT Date |
| 112 | Best SAT Score | Mirror | MIRROR | 112 | ✅ | Test Scores → Test Scores.Best SAT Score |
| 113 | Best SAT Date | Mirror | MIRROR | 113 | ✅ | Test Scores → Test Scores.Best SAT Date |
| 114 | Latest ACT Score | Mirror | MIRROR | 114 | ✅ | Test Scores → Test Scores.Latest ACT Score |
| 115 | Latest ACT Date | Mirror | MIRROR | 115 | ✅ | Test Scores → Test Scores.Latest ACT Date |
| 116 | Best ACT Score | Mirror | MIRROR | 116 | ✅ | Test Scores → Test Scores.Best ACT Score |
| 117 | Best ACT Date | Mirror | MIRROR | 117 | ✅ | Test Scores → Test Scores.Best ACT Date |
| 118 | Latest PSAT Score | Mirror | MIRROR | 118 | ✅ | Test Scores → Test Scores.Latest PSAT Score |
| 119 | Latest PSAT Date | Mirror | MIRROR | 119 | ✅ | Test Scores → Test Scores.Latest PSAT Date |
| 120 | Best PSAT Score | Mirror | MIRROR | 120 | ✅ | Test Scores → Test Scores.Best PSAT Score |
| 121 | Best PSAT Date | Mirror | MIRROR | 121 | ✅ | Test Scores → Test Scores.Best PSAT Date |
| 122 | College Planning | Connect Boards | LINK | 122 | ✅ | → College Planning (K6, two-way) |
| 123 | College Offer Accepted | Mirror | MIRROR | 123 | ✅ | College Planning → College Planning.College Offer Accepted |
| 124 | Major or Field of Study | Mirror | MIRROR | 124 | ✅ | College Planning → College Planning.Major or Field of Study |
| 125 | Year Starting College | Mirror | MIRROR | 125 | ✅ | College Planning → College Planning.Year Starting College |
| 126 | Notes | Text | COPY | 126 | ✅ |  |
| 128 | Legacy Note (Student) | Long Text | LEGACY NOTE | 127 | ✅ |  |
| 129 | Student Info Form (link) (Legacy) | Link | COPY | 128 | ✅ |  |
| 130 | Enrollment Consents Form (link) (Legacy) | Link | COPY | 129 | ✅ |  |
| 131 | Legacy Student Record ID | Text | COPY | 130 | ✅ |  |
| 132 | Legacy Unique ID | Text | COPY | 131 | ✅ |  |
| 133 | Legacy Student # | Text | MERGE | 132 | ✅ |  |
| 134 | Student Tags | Dropdown | MAP | 133 | ✅ | guide gives no fixed list ('Every distinct tag in the export.'); Monday has 21 |

</details>

<details><summary><b>Family Database</b> — 52/52 columns OK</summary>

| # | Column (guide) | Type | HOW | Monday place | ✓ | Problems / note |
|---|---|---|---|---|---|---|
| 1 | Item Name (Family / Account) | Item name | COPY | 1 | ✅ |  |
| 2 | Account ID | Text | COPY | 2 | ✅ |  |
| 3 | Family Status | Status | MAP | 3 | ✅ |  |
| 4 | Family Category | Status | MAP | 4 | ✅ |  |
| 5 | Director | People | MAP | 5 | ✅ |  |
| 6 | Success Coach | People | EMPTY | 6 | ✅ |  |
| 7 | Enrolled Date (Family) | Mirror | MIRROR | 7 | ✅ | Leads Pipeline → Leads Pipeline.Enrolled Date (Family) |
| 8 | Google Drive | Mirror | MIRROR | 8 | ✅ | Leads Pipeline → Leads Pipeline.Google Drive |
| 9 | Students Database | Connect Boards | LINK | 9 | ✅ | → Student Database (K2, two-way) |
| 10 | Grade(s) | Mirror | MIRROR | 10 | ✅ | Students Database → Student Database.Grade Level |
| 11 | Student Status(es) | Mirror | MIRROR | 11 | ✅ | Students Database → Student Database.Status |
| 12 | Enrolled Students | Mirror | MIRROR | 12 | ✅ | Leads Pipeline → Leads Pipeline.Enrolled Students |
| 13 | Primary Role | Mirror | MIRROR | 13 | ✅ | Leads Pipeline → Leads Pipeline.Primary Role |
| 14 | Primary First Name | Mirror | MIRROR | 14 | ✅ | Leads Pipeline → Leads Pipeline.Primary First Name |
| 15 | Primary Last Name | Mirror | MIRROR | 15 | ✅ | Leads Pipeline → Leads Pipeline.Primary Last Name |
| 16 | Primary Email | Mirror | MIRROR | 16 | ✅ | Leads Pipeline → Leads Pipeline.Primary Email |
| 17 | Primary Email 2 | Mirror | MIRROR | 17 | ✅ | Leads Pipeline → Leads Pipeline.Primary Email 2 |
| 18 | Primary Mobile Phone | Mirror | MIRROR | 18 | ✅ | Leads Pipeline → Leads Pipeline.Primary Mobile Phone |
| 19 | Primary Home Phone | Mirror | MIRROR | 19 | ✅ | Leads Pipeline → Leads Pipeline.Primary Home Phone |
| 20 | Primary Address | Mirror | MIRROR | 20 | ✅ | Leads Pipeline → Leads Pipeline.Primary Address |
| 21 | Primary City | Mirror | MIRROR | 21 | ✅ | Leads Pipeline → Leads Pipeline.Primary City |
| 22 | Primary State | Mirror | MIRROR | 22 | ✅ | Leads Pipeline → Leads Pipeline.Primary State |
| 23 | Primary Zipcode | Mirror | MIRROR | 23 | ✅ | Leads Pipeline → Leads Pipeline.Primary Zipcode |
| 24 | Secondary Role | Mirror | MIRROR | 24 | ✅ | Leads Pipeline → Leads Pipeline.Secondary Role |
| 25 | Secondary First Name | Mirror | MIRROR | 25 | ✅ | Leads Pipeline → Leads Pipeline.Secondary First Name |
| 26 | Secondary Last Name | Mirror | MIRROR | 26 | ✅ | Leads Pipeline → Leads Pipeline.Secondary Last Name |
| 27 | Secondary Email | Mirror | MIRROR | 27 | ✅ | Leads Pipeline → Leads Pipeline.Secondary Email |
| 28 | Secondary Mobile Phone | Mirror | MIRROR | 28 | ✅ | Leads Pipeline → Leads Pipeline.Secondary Mobile Phone |
| 29 | Secondary Contact Deceased | Mirror | MIRROR | 29 | ✅ | Leads Pipeline → Leads Pipeline.Secondary Contact Deceased |
| 30 | Au Pair / Nanny Name | Mirror | MIRROR | 30 | ✅ | Leads Pipeline → Leads Pipeline.Au Pair / Nanny Name |
| 31 | Au Pair / Nanny Email | Mirror | MIRROR | 31 | ✅ | Leads Pipeline → Leads Pipeline.Au Pair / Nanny Email |
| 32 | Au Pair / Nanny Mobile Phone | Mirror | MIRROR | 32 | ✅ | Leads Pipeline → Leads Pipeline.Au Pair / Nanny Mobile Phone |
| 33 | Other Family Members / Additional Caregivers | Mirror | MIRROR | 33 | ✅ | Leads Pipeline → Leads Pipeline.Other Family Members / Additional Caregivers |
| 34 | Emergency Contact Name | Mirror | MIRROR | 34 | ✅ | Leads Pipeline → Leads Pipeline.Emergency Contact Name |
| 35 | Emergency Contact Relationship | Mirror | MIRROR | 35 | ✅ | Leads Pipeline → Leads Pipeline.Emergency Contact Relationship |
| 36 | Emergency Contact Phone | Mirror | MIRROR | 36 | ✅ | Leads Pipeline → Leads Pipeline.Emergency Contact Phone |
| 37 | Emergency Contact Email | Mirror | MIRROR | 37 | ✅ | Leads Pipeline → Leads Pipeline.Emergency Contact Email |
| 38 | Emergency Contact Address | Mirror | MIRROR | 38 | ✅ | Leads Pipeline → Leads Pipeline.Emergency Contact Address |
| 39 | Doctor | Mirror | MIRROR | 39 | ✅ | Leads Pipeline → Leads Pipeline.Doctor |
| 40 | Doctor's Phone | Mirror | MIRROR | 40 | ✅ | Leads Pipeline → Leads Pipeline.Doctor |
| 41 | Medical Care Authorized | Mirror | MIRROR | 41 | ✅ | Leads Pipeline → Leads Pipeline.Medical Care Authorized |
| 42 | Emergency Costs Accepted | Mirror | MIRROR | 42 | ✅ | Leads Pipeline → Leads Pipeline.Emergency Costs Accepted |
| 43 | Emergency Release Signed Date | Mirror | MIRROR | 43 | ✅ | Leads Pipeline → Leads Pipeline.Emergency Release Signed Date |
| 44 | Emergency Release Signed By | Mirror | MIRROR | 44 | ✅ | Leads Pipeline → Leads Pipeline.Emergency Release Signed By |
| 45 | Google Review OK? | Status | MAP | 45 | ✅ |  |
| 46 | Review Given Date | Date | COPY | 46 | ✅ |  |
| 47 | Acknowledgements Status | Status | EMPTY | 47 | ✅ |  |
| 48 | Acknowledgements Signed Date | Date | EMPTY | 48 | ✅ |  |
| 49 | Acknowledgements PDF | Files | EMPTY | 49 | ✅ |  |
| 50 | Leads Pipeline | Connect Boards | LINK | 50 | ✅ | → Leads Pipeline (K1, two-way) |
| 51 | Legacy Contact ID | Mirror | MIRROR | 51 | ✅ | Leads Pipeline → Leads Pipeline.Legacy Contact ID |
| 52 | Contact Tags | Dropdown | MAP | 52 | ✅ | guide gives no fixed list ('Every distinct tag in the export.'); Monday has 66 |

</details>

<details><summary><b>Test Scores</b> — 156/156 columns OK</summary>

| # | Column (guide) | Type | HOW | Monday place | ✓ | Problems / note |
|---|---|---|---|---|---|---|
| 1 | Item Name (Student) | Item name | COPY | 1 | ✅ |  |
| 2 | Student | Connect Boards | LINK | 2 | ✅ | → Student Database (K5, two-way) |
| 3 | Student Status | Mirror | MIRROR | 3 | ✅ | Student → Student Database.Status |
| 4 | Student ID | Mirror | MIRROR | 4 | ✅ | Student → Student Database.Student ID |
| 5 | Grade Level | Mirror | MIRROR | 5 | ✅ | Student → Student Database.Grade Level |
| 6 | Graduation Year | Mirror | MIRROR | 6 | ✅ | Student → Student Database.Graduation Year |
| 7 | Upcoming SAT Date | Mirror | MIRROR | 7 | ✅ | Student → Student Database.Upcoming SAT Date |
| 8 | Upcoming ACT Date | Mirror | MIRROR | 8 | ✅ | Student → Student Database.Upcoming ACT Date |
| 9 | Upcoming PSAT Date | Mirror | MIRROR | 9 | ✅ | Student → Student Database.Upcoming PSAT Date |
| 10 | Latest SAT Score | Numbers | CALCULATE | 10 | ✅ |  |
| 11 | Latest SAT Date | Date | CALCULATE | 11 | ✅ |  |
| 12 | Best SAT Score | Numbers | CALCULATE | 12 | ✅ |  |
| 13 | Best SAT Date | Date | CALCULATE | 13 | ✅ |  |
| 14 | Latest ACT Score | Numbers | CALCULATE | 14 | ✅ |  |
| 15 | Latest ACT Date | Date | CALCULATE | 15 | ✅ |  |
| 16 | Best ACT Score | Numbers | CALCULATE | 16 | ✅ |  |
| 17 | Best ACT Date | Date | CALCULATE | 17 | ✅ |  |
| 18 | Latest PSAT Score | Numbers | CALCULATE | 18 | ✅ |  |
| 19 | Latest PSAT Date | Date | CALCULATE | 19 | ✅ |  |
| 20 | Best PSAT Score | Numbers | CALCULATE | 20 | ✅ |  |
| 21 | Best PSAT Date | Date | CALCULATE | 21 | ✅ |  |
| 22 | Test Date - Pr.SAT 1 | Date | COPY | 22 | ✅ |  |
| 23 | Format - Pr.SAT 1 | Status | EMPTY | 23 | ✅ |  |
| 24 | Composite Score - Pr.SAT 1 | Numbers | COPY | 24 | ✅ |  |
| 25 | Composite Percentile - Pr.SAT 1 | Numbers | COPY | 25 | ✅ |  |
| 26 | Reading & Writing - Pr.SAT 1 | Numbers | COPY | 26 | ✅ |  |
| 27 | Math - Pr.SAT 1 | Numbers | COPY | 27 | ✅ |  |
| 28 | Notes - Pr.SAT 1 | Text | COPY | 28 | ✅ |  |
| 29 | Test Date - Pr.SAT 2 | Date | COPY | 29 | ✅ |  |
| 30 | Format - Pr.SAT 2 | Status | EMPTY | 30 | ✅ |  |
| 31 | Composite Score - Pr.SAT 2 | Numbers | COPY | 31 | ✅ |  |
| 32 | Composite Percentile - Pr.SAT 2 | Numbers | COPY | 32 | ✅ |  |
| 33 | Reading & Writing - Pr.SAT 2 | Numbers | COPY | 33 | ✅ |  |
| 34 | Math - Pr.SAT 2 | Numbers | COPY | 34 | ✅ |  |
| 35 | Notes - Pr.SAT 2 | Text | COPY | 35 | ✅ |  |
| 36 | Test Date - Pr.SAT 3 | Date | COPY | 36 | ✅ |  |
| 37 | Format - Pr.SAT 3 | Status | EMPTY | 37 | ✅ |  |
| 38 | Composite Score - Pr.SAT 3 | Numbers | COPY | 38 | ✅ |  |
| 39 | Composite Percentile - Pr.SAT 3 | Numbers | COPY | 39 | ✅ |  |
| 40 | Reading & Writing - Pr.SAT 3 | Numbers | COPY | 40 | ✅ |  |
| 41 | Math - Pr.SAT 3 | Numbers | COPY | 41 | ✅ |  |
| 42 | Notes - Pr.SAT 3 | Text | COPY | 42 | ✅ |  |
| 43 | Test Date - Pr.SAT 4 | Date | COPY | 43 | ✅ |  |
| 44 | Format - Pr.SAT 4 | Status | EMPTY | 44 | ✅ |  |
| 45 | Composite Score - Pr.SAT 4 | Numbers | COPY | 45 | ✅ |  |
| 46 | Composite Percentile - Pr.SAT 4 | Numbers | COPY | 46 | ✅ |  |
| 47 | Reading & Writing - Pr.SAT 4 | Numbers | COPY | 47 | ✅ |  |
| 48 | Math - Pr.SAT 4 | Numbers | COPY | 48 | ✅ |  |
| 49 | Notes - Pr.SAT 4 | Text | COPY | 49 | ✅ |  |
| 50 | Test Date - Ac.SAT 1 | Date | COPY | 50 | ✅ |  |
| 51 | Composite Score - Ac.SAT 1 | Numbers | COPY | 51 | ✅ |  |
| 52 | Composite Percentile - Ac.SAT 1 | Numbers | COPY | 52 | ✅ |  |
| 53 | Reading & Writing - Ac.SAT 1 | Numbers | COPY | 53 | ✅ |  |
| 54 | Math - Ac.SAT 1 | Numbers | COPY | 54 | ✅ |  |
| 55 | Notes - Ac.SAT 1 | Text | COPY | 55 | ✅ |  |
| 56 | Test Date - Ac.SAT 2 | Date | COPY | 56 | ✅ |  |
| 57 | Composite Score - Ac.SAT 2 | Numbers | COPY | 57 | ✅ |  |
| 58 | Composite Percentile - Ac.SAT 2 | Numbers | COPY | 58 | ✅ |  |
| 59 | Reading & Writing - Ac.SAT 2 | Numbers | COPY | 59 | ✅ |  |
| 60 | Math - Ac.SAT 2 | Numbers | COPY | 60 | ✅ |  |
| 61 | Notes - Ac.SAT 2 | Text | COPY | 61 | ✅ |  |
| 62 | Test Date - Ac.SAT 3 | Date | COPY | 62 | ✅ |  |
| 63 | Composite Score - Ac.SAT 3 | Numbers | COPY | 63 | ✅ |  |
| 64 | Composite Percentile - Ac.SAT 3 | Numbers | COPY | 64 | ✅ |  |
| 65 | Reading & Writing - Ac.SAT 3 | Numbers | COPY | 65 | ✅ |  |
| 66 | Math - Ac.SAT 3 | Numbers | COPY | 66 | ✅ |  |
| 67 | Notes - Ac.SAT 3 | Text | COPY | 67 | ✅ |  |
| 68 | Test Date - Pr.ACT 1 | Date | COPY | 68 | ✅ |  |
| 69 | Composite Score - Pr.ACT 1 | Numbers | COPY | 69 | ✅ |  |
| 70 | Composite Percentile - Pr.ACT 1 | Numbers | COPY | 70 | ✅ |  |
| 71 | English - Pr.ACT 1 | Numbers | COPY | 71 | ✅ |  |
| 72 | Math - Pr.ACT 1 | Numbers | COPY | 72 | ✅ |  |
| 73 | Reading - Pr.ACT 1 | Numbers | COPY | 73 | ✅ |  |
| 74 | Science - Pr.ACT 1 | Numbers | COPY | 74 | ✅ |  |
| 75 | Notes - Pr.ACT 1 | Text | COPY | 75 | ✅ |  |
| 76 | Test Date - Pr.ACT 2 | Date | COPY | 76 | ✅ |  |
| 77 | Composite Score - Pr.ACT 2 | Numbers | COPY | 77 | ✅ |  |
| 78 | Composite Percentile - Pr.ACT 2 | Numbers | COPY | 78 | ✅ |  |
| 79 | English - Pr.ACT 2 | Numbers | COPY | 79 | ✅ |  |
| 80 | Math - Pr.ACT 2 | Numbers | COPY | 80 | ✅ |  |
| 81 | Reading - Pr.ACT 2 | Numbers | COPY | 81 | ✅ |  |
| 82 | Science - Pr.ACT 2 | Numbers | COPY | 82 | ✅ |  |
| 83 | Notes - Pr.ACT 2 | Text | COPY | 83 | ✅ |  |
| 84 | Test Date - Pr.ACT 3 | Date | COPY | 84 | ✅ |  |
| 85 | Composite Score - Pr.ACT 3 | Numbers | COPY | 85 | ✅ |  |
| 86 | Composite Percentile - Pr.ACT 3 | Numbers | COPY | 86 | ✅ |  |
| 87 | English - Pr.ACT 3 | Numbers | COPY | 87 | ✅ |  |
| 88 | Math - Pr.ACT 3 | Numbers | COPY | 88 | ✅ |  |
| 89 | Reading - Pr.ACT 3 | Numbers | COPY | 89 | ✅ |  |
| 90 | Science - Pr.ACT 3 | Numbers | COPY | 90 | ✅ |  |
| 91 | Notes - Pr.ACT 3 | Text | COPY | 91 | ✅ |  |
| 92 | Test Date - Pr.ACT 4 | Date | COPY | 92 | ✅ |  |
| 93 | Composite Score - Pr.ACT 4 | Numbers | COPY | 93 | ✅ |  |
| 94 | Composite Percentile - Pr.ACT 4 | Numbers | COPY | 94 | ✅ |  |
| 95 | English - Pr.ACT 4 | Numbers | COPY | 95 | ✅ |  |
| 96 | Math - Pr.ACT 4 | Numbers | COPY | 96 | ✅ |  |
| 97 | Reading - Pr.ACT 4 | Numbers | COPY | 97 | ✅ |  |
| 98 | Science - Pr.ACT 4 | Numbers | COPY | 98 | ✅ |  |
| 99 | Notes - Pr.ACT 4 | Text | COPY | 99 | ✅ |  |
| 100 | Test Date - Ac.ACT 1 | Date | COPY | 100 | ✅ |  |
| 101 | Format - Ac.ACT 1 | Status | EMPTY | 101 | ✅ |  |
| 102 | Composite Score - Ac.ACT 1 | Numbers | COPY | 102 | ✅ |  |
| 103 | Composite Percentile - Ac.ACT 1 | Numbers | COPY | 103 | ✅ |  |
| 104 | English - Ac.ACT 1 | Numbers | COPY | 104 | ✅ |  |
| 105 | Math - Ac.ACT 1 | Numbers | COPY | 105 | ✅ |  |
| 106 | Reading - Ac.ACT 1 | Numbers | COPY | 106 | ✅ |  |
| 107 | Science - Ac.ACT 1 | Numbers | COPY | 107 | ✅ |  |
| 108 | Notes - Ac.ACT 1 | Text | COPY | 108 | ✅ |  |
| 109 | Test Date - Ac.ACT 2 | Date | COPY | 109 | ✅ |  |
| 110 | Format - Ac.ACT 2 | Status | EMPTY | 110 | ✅ |  |
| 111 | Composite Score - Ac.ACT 2 | Numbers | COPY | 111 | ✅ |  |
| 112 | Composite Percentile - Ac.ACT 2 | Numbers | COPY | 112 | ✅ |  |
| 113 | English - Ac.ACT 2 | Numbers | COPY | 113 | ✅ |  |
| 114 | Math - Ac.ACT 2 | Numbers | COPY | 114 | ✅ |  |
| 115 | Reading - Ac.ACT 2 | Numbers | COPY | 115 | ✅ |  |
| 116 | Science - Ac.ACT 2 | Numbers | COPY | 116 | ✅ |  |
| 117 | Notes - Ac.ACT 2 | Text | COPY | 117 | ✅ |  |
| 118 | Test Date - Ac.ACT 3 | Date | COPY | 118 | ✅ |  |
| 119 | Format - Ac.ACT 3 | Status | EMPTY | 119 | ✅ |  |
| 120 | Composite Score - Ac.ACT 3 | Numbers | COPY | 120 | ✅ |  |
| 121 | Composite Percentile - Ac.ACT 3 | Numbers | COPY | 121 | ✅ |  |
| 122 | English - Ac.ACT 3 | Numbers | COPY | 122 | ✅ |  |
| 123 | Math - Ac.ACT 3 | Numbers | COPY | 123 | ✅ |  |
| 124 | Reading - Ac.ACT 3 | Numbers | COPY | 124 | ✅ |  |
| 125 | Science - Ac.ACT 3 | Numbers | COPY | 125 | ✅ |  |
| 126 | Notes - Ac.ACT 3 | Text | COPY | 126 | ✅ |  |
| 127 | Test Date - Pr.PSAT 1 | Date | COPY | 127 | ✅ |  |
| 128 | Composite Score - Pr.PSAT 1 | Numbers | COPY | 128 | ✅ |  |
| 129 | Composite Percentile - Pr.PSAT 1 | Numbers | COPY | 129 | ✅ |  |
| 130 | Reading & Writing - Pr.PSAT 1 | Numbers | COPY | 130 | ✅ |  |
| 131 | Math - Pr.PSAT 1 | Numbers | COPY | 131 | ✅ |  |
| 132 | Notes - Pr.PSAT 1 | Text | COPY | 132 | ✅ |  |
| 133 | Test Date - Pr.PSAT 2 | Date | COPY | 133 | ✅ |  |
| 134 | Composite Score - Pr.PSAT 2 | Numbers | COPY | 134 | ✅ |  |
| 135 | Composite Percentile - Pr.PSAT 2 | Numbers | COPY | 135 | ✅ |  |
| 136 | Reading & Writing - Pr.PSAT 2 | Numbers | COPY | 136 | ✅ |  |
| 137 | Math - Pr.PSAT 2 | Numbers | COPY | 137 | ✅ |  |
| 138 | Notes - Pr.PSAT 2 | Text | COPY | 138 | ✅ |  |
| 139 | Test Date - Pr.PSAT 3 | Date | COPY | 139 | ✅ |  |
| 140 | Composite Score - Pr.PSAT 3 | Numbers | COPY | 140 | ✅ |  |
| 141 | Composite Percentile - Pr.PSAT 3 | Numbers | COPY | 141 | ✅ |  |
| 142 | Reading & Writing - Pr.PSAT 3 | Numbers | COPY | 142 | ✅ |  |
| 143 | Math - Pr.PSAT 3 | Numbers | COPY | 143 | ✅ |  |
| 144 | Notes - Pr.PSAT 3 | Text | COPY | 144 | ✅ |  |
| 145 | Test Date - Ac.PSAT 1 | Date | COPY | 145 | ✅ |  |
| 146 | Composite Score - Ac.PSAT 1 | Numbers | COPY | 146 | ✅ |  |
| 147 | Composite Percentile - Ac.PSAT 1 | Numbers | COPY | 147 | ✅ |  |
| 148 | Reading & Writing - Ac.PSAT 1 | Numbers | COPY | 148 | ✅ |  |
| 149 | Math - Ac.PSAT 1 | Numbers | COPY | 149 | ✅ |  |
| 150 | Notes - Ac.PSAT 1 | Text | COPY | 150 | ✅ |  |
| 151 | Test Date - Ac.PSAT 2 | Date | COPY | 151 | ✅ |  |
| 152 | Composite Score - Ac.PSAT 2 | Numbers | COPY | 152 | ✅ |  |
| 153 | Composite Percentile - Ac.PSAT 2 | Numbers | COPY | 153 | ✅ |  |
| 154 | Reading & Writing - Ac.PSAT 2 | Numbers | COPY | 154 | ✅ |  |
| 155 | Math - Ac.PSAT 2 | Numbers | COPY | 155 | ✅ |  |
| 156 | Notes - Ac.PSAT 2 | Text | COPY | 156 | ✅ |  |

</details>

<details><summary><b>College Planning</b> — 61/61 columns OK</summary>

| # | Column (guide) | Type | HOW | Monday place | ✓ | Problems / note |
|---|---|---|---|---|---|---|
| 1 | Item Name (Student) | Item name | COPY | 1 | ✅ |  |
| 2 | Student | Connect Boards | LINK | 2 | ✅ | → Student Database (K6, two-way) |
| 3 | Student Status | Mirror | MIRROR | 3 | ✅ | Student → Student Database.Status |
| 4 | Year Starting College | Date | COPY | 4 | ✅ |  |
| 5 | College Offer Accepted | Text | COPY | 5 | ✅ |  |
| 6 | Major or Field of Study | Text | COPY | 6 | ✅ |  |
| 7 | Enrolled in TC College Planning | Status | MAP | 7 | ✅ |  |
| 8 | Imported College Bound Notes | Long Text | COPY | 8 | ✅ |  |
| 9 | College Application 1 | Text | COPY | 9 | ✅ |  |
| 10 | Admission Type 1 | Dropdown | MAP | 10 | ✅ |  |
| 11 | Application Notes 1 | Text | COPY | 11 | ✅ |  |
| 12 | College Application 2 | Text | COPY | 12 | ✅ |  |
| 13 | Admission Type 2 | Dropdown | MAP | 13 | ✅ |  |
| 14 | Application Notes 2 | Text | COPY | 14 | ✅ |  |
| 15 | College Application 3 | Text | COPY | 15 | ✅ |  |
| 16 | Admission Type 3 | Dropdown | MAP | 16 | ✅ |  |
| 17 | Application Notes 3 | Text | COPY | 17 | ✅ |  |
| 18 | College Application 4 | Text | COPY | 18 | ✅ |  |
| 19 | Admission Type 4 | Dropdown | MAP | 19 | ✅ |  |
| 20 | Application Notes 4 | Text | COPY | 20 | ✅ |  |
| 21 | College Application 5 | Text | COPY | 21 | ✅ |  |
| 22 | Admission Type 5 | Dropdown | MAP | 22 | ✅ |  |
| 23 | Application Notes 5 | Text | COPY | 23 | ✅ |  |
| 24 | College Application 6 | Text | COPY | 24 | ✅ |  |
| 25 | Admission Type 6 | Dropdown | MAP | 25 | ✅ |  |
| 26 | Application Notes 6 | Text | COPY | 26 | ✅ |  |
| 27 | College Application 7 | Text | COPY | 27 | ✅ |  |
| 28 | Admission Type 7 | Dropdown | MAP | 28 | ✅ |  |
| 29 | Application Notes 7 | Text | COPY | 29 | ✅ |  |
| 30 | College Application 8 | Text | COPY | 30 | ✅ |  |
| 31 | Admission Type 8 | Dropdown | MAP | 31 | ✅ |  |
| 32 | Application Notes 8 | Text | COPY | 32 | ✅ |  |
| 33 | College Application 9 | Text | COPY | 33 | ✅ |  |
| 34 | Admission Type 9 | Dropdown | MAP | 34 | ✅ |  |
| 35 | Application Notes 9 | Text | COPY | 35 | ✅ |  |
| 36 | College Application 10 | Text | COPY | 36 | ✅ |  |
| 37 | Admission Type 10 | Dropdown | MAP | 37 | ✅ |  |
| 38 | Application Notes 10 | Text | COPY | 38 | ✅ |  |
| 39 | Additional Applications | Long Text | EMPTY | 39 | ✅ |  |
| 40 | College Offer 1 | Text | COPY | 40 | ✅ |  |
| 41 | College Offer 2 | Text | COPY | 41 | ✅ |  |
| 42 | College Offer 3 | Text | COPY | 42 | ✅ |  |
| 43 | College Offer 4 | Text | COPY | 43 | ✅ |  |
| 44 | College Offer 5 | Text | COPY | 44 | ✅ |  |
| 45 | Additional College Offers | Long Text | EMPTY | 45 | ✅ |  |
| 46 | School 1 | Text | EMPTY | 46 | ✅ |  |
| 47 | Scholarship 1 | Text | COPY | 47 | ✅ |  |
| 48 | Scholarship Value 1 | Numbers | COPY | 48 | ✅ |  |
| 49 | School 2 | Text | EMPTY | 49 | ✅ |  |
| 50 | Scholarship 2 | Text | COPY | 50 | ✅ |  |
| 51 | Scholarship Value 2 | Numbers | COPY | 51 | ✅ |  |
| 52 | School 3 | Text | EMPTY | 52 | ✅ |  |
| 53 | Scholarship 3 | Text | COPY | 53 | ✅ |  |
| 54 | Scholarship Value 3 | Numbers | COPY | 54 | ✅ |  |
| 55 | School 4 | Text | EMPTY | 55 | ✅ |  |
| 56 | Scholarship 4 | Text | COPY | 56 | ✅ |  |
| 57 | Scholarship Value 4 | Numbers | COPY | 57 | ✅ |  |
| 58 | School 5 | Text | EMPTY | 58 | ✅ |  |
| 59 | Scholarship 5 | Text | COPY | 59 | ✅ |  |
| 60 | Scholarship Value 5 | Numbers | COPY | 60 | ✅ |  |
| 61 | Additional Scholarship Offers | Long Text | EMPTY | 61 | ✅ |  |

</details>

## 4. Check by eye in Monday (the API does not return these)

| Board | What | Guide says |
|---|---|---|
| Leads Pipeline | Hidden columns (12) — hidden in every view except 'Legacy Info' | Director (Legacy), Inquiry Owner (Legacy), Meeting Lead (Legacy), Pipeline Tags, Legacy Note (Family), Guardian Info & Emergency Release Form (link) (Legacy), Family Info Form (Prefill) (Legacy), Legacy Contact ID, Legacy Unique ID, Legacy Pipeline ID(s), Legacy Lead #, Legacy Prospect # |
| Leads Pipeline | View filters / sorts / shown columns (column 10 'View(s)') | 10 views: Active Pipeline · Follow-ups Due · Evaluations without Results Meeting · Emergency Info · Sales Details · Web Inquiries · Source Review · Needs Review · Partners · Legacy Info |
| Leads Pipeline — Subitems | Hidden columns (1) — hidden in every view except 'Legacy Info' | Legacy Note (Student) |
| Student Database | Hidden columns (7) — hidden in every view except 'Legacy Info' | Legacy Note (Student), Student Info Form (link) (Legacy), Enrollment Consents Form (link) (Legacy), Legacy Student Record ID, Legacy Unique ID, Legacy Student #, Student Tags |
| Student Database | Locked (view-only, edit = board owners) | Primary Mobile Phone, Primary Email, Secondary Contact Deceased, Emergency Contact Name, Emergency Contact Phone, Doctor, Doctor's Phone |
| Student Database | View filters / sorts / shown columns (column 10 'View(s)') | 9 views: All Students · Active Students · Watchlist · Health & Learning · Evaluations · Enrollment History · Test Prep · College Planning · Legacy Info |
| Family Database | Hidden columns (1) — hidden in every view except 'Legacy Info' | Legacy Contact ID |
| Family Database | View filters / sorts / shown columns (column 10 'View(s)') | 6 views: All Families · Active Families · Inactive Families · Acknowledgements · Emergency Info · Legacy Info |
| Test Scores | View filters / sorts / shown columns (column 10 'View(s)') | 4 views: All Tests · SAT · ACT · PSAT |
| College Planning | View filters / sorts / shown columns (column 10 'View(s)') | 5 views: All · Colleges Applied To · College Offers · College Offer Accepted · Scholarship Offers |

Per-column CSV: `Data_Migration/output/structure_check/columns.csv` (567 rows).
