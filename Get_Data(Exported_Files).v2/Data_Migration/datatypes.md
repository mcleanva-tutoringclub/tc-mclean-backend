# Data Types – Columns of the Cleaned Data

> Profiled on **2026-11-24** from each folder's final file
> (`Data_Cleaning/<Folder>/output/Stage_4/Cleaned_Data.csv`), after Stages 1–4.
> Each column's type was **detected from its actual values**, not its name.
> "Filled" = rows with a value; "Distinct" = different values.
> Examples are shown only for non-personal types (dates, numbers, categories);
> names, emails, phones and free text are shown as "—".
> Re-profile after a new export – counts and some types can change.

## Type legend → monday column

Formats for each monday column are in `monday_web_search.md` §6.

| Data type | How it was detected | monday column | Conversion / note |
|---|---|---|---|
| ID | `Contact ID`, `ID`, `Unique ID` | Text (`ontraport_id`) | Upsert key; keep as text |
| Lookup (Primary Contact) | `1234: Name (email) - Added 123…` | Connect boards → Family board | Parse id → monday item id |
| Email | ≥ 90 % look like an email | Email | `{"email": x, "text": x}` |
| Phone | Phone/SMS/Fax column, ≥ 80 % look like phone numbers | Phone | Normalise to E.164 + `US` |
| Date | `M-D-YYYY`, `YYYY-MM-DD` or `M/D/YYYY` | Date | Convert to `YYYY-MM-DD` |
| Date & time | `M-D-YYYY hh:mm AM (EST)` | Date (with time) | Convert EST/EDT → UTC `YYYY-MM-DD HH:MM:SS` |
| Unix timestamp | "(Unix)" column, numeric seconds | Date (with time) | Convert seconds → UTC date |
| URL | All values start with http(s):// | Link | Must start with http(s):// |
| Yes / No | Only Yes/No/True/False style values | Checkbox (or Status) | Yes → checked; No → empty |
| Number | ≥ 95 % numeric (zip codes excluded) | Numbers | Send as string |
| Currency | ≥ 90 % like `$1,098.00` | Numbers (unit `$`) | Strip `$` and `,` → `"1098.00"` |
| Category | ≤ 40 different short values (≤ 60 chars) that repeat | Status (≤40 labels, ≤30 chars) / Dropdown | `create_labels_if_missing` |
| Multi-select list | Comma-separated values from a small set (check: some single labels contain commas) | Dropdown | Split on comma → labels |
| Notes (merged) | The 5 Ontraport note columns (Stage 2) | Updates | Split on divider; one update per note |
| Long text | Longer than 255 chars or has line breaks | Long text | ≤ 2,000 chars |
| Long text (> 2,000 chars) | Some values over 2,000 chars | Long text (truncate) or Update | Over the 2,000-char limit |
| Text | Anything else (names, addresses, free text) | Text |  |
| Empty | No values in this export | — (skip or create empty) | No values in this export |

## Summary – columns per data type

| Data type | Contacts | Pipeline | Students |
|---|---|---|---|
| ID | 2 | 2 | 2 |
| Lookup (Primary Contact) | 0 | 1 | 1 |
| Email | 7 | 2 | 6 |
| Phone | 10 | 4 | 9 |
| Date | 2 | 1 | 36 |
| Date & time | 2 | 6 | 8 |
| Unix timestamp | 3 | 6 | 10 |
| URL | 1 | 0 | 5 |
| Yes / No | 7 | 19 | 39 |
| Number | 1 | 6 | 105 |
| Currency | 0 | 3 | 5 |
| Category | 24 | 25 | 31 |
| Multi-select list | 3 | 5 | 15 |
| Notes (merged) | 5 | 5 | 5 |
| Long text | 5 | 16 | 15 |
| Long text (> 2,000 chars) | 0 | 1 | 3 |
| Text | 48 | 28 | 78 |
| Empty | 32 | 2 | 87 |
| **Total columns** | **152** | **132** | **460** |

---
## Contacts → `Family_Database` board

Source: `Data_Cleaning/Contacts/output/Stage_4/Cleaned_Data.csv` · **2474 rows x 152 columns**

| # | Column | Data type | Filled | Distinct | Max length | Example | monday column |
|---|---|---|---|---|---|---|---|
| 1 | ABC Family Category | Category | 104 | 3 | 1 | `A`, `B`, `C` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 2 | Family Status | Category | 2390 | 7 | 13 | `Lost`, `Past`, `Lead`, `Inquiry` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 3 | Au Pair / Nanny Name | Text | 45 | 45 | 24 | — | Text |
| 4 | Au Pair / Nanny Email | Email | 25 | 25 | 33 | — | Email |
| 5 | Au Pair / Nanny SMS | Phone | 44 | 44 | 14 | — | Phone |
| 6 | Name | Text | 2351 | 2334 | 41 | — | Text |
| 7 | Guardian Role | Category | 1319 | 6 | 12 | `Parent`, `Aunt / Uncle`, `Grandparent`, `Other` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 8 | Gender | Category | 1194 | 2 | 6 | `Female`, `Male` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 9 | Title | Text | 65 | 48 | 34 | — | Text |
| 10 | First Name | Text | 2342 | 1278 | 25 | — | Text |
| 11 | Last Name | Text | 2229 | 1864 | 23 | — | Text |
| 12 | Preferred Name / Phonetic | Text | 90 | 85 | 60 | — | Text |
| 13 | Email | Email | 2273 | 2271 | 49 | — | Email |
| 14 | Bulk Email Status | Category | 2474 | 3 | 31 | `Single Opt-in`, `Transactional and personal o`, `Unconfirmed` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 15 | Email 2 | Email | 83 | 83 | 35 | — | Email |
| 16 | SMS Number | Phone | 2159 | 2143 | 14 | — | Phone |
| 17 | Bulk SMS Status | Category | 2474 | 2 | 12 | `Unsubscribed`, `Opt-In` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 18 | Home Phone | Phone | 379 | 375 | 15 | — | Phone |
| 19 | Address | Text | 1044 | 1040 | 37 | — | Text |
| 20 | Address 2 | Text | 90 | 42 | 17 | — | Text |
| 21 | City | Text | 1154 | 45 | 17 | — | Text |
| 22 | State | Category | 1171 | 10 | 11 | `Virginia`, `Maryland`, `D.C.`, `Distric` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 23 | Zip Code | Text | 1331 | 112 | 10 | — | Text |
| 24 | Country | Category | 1166 | 3 | 13 | `United States`, `Unite`, `Philippines` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 25 | Preferred Communication | Text | 3 | 3 | 15 | — | Text |
| 26 | Deceased | Yes / No | 2474 | 1 | 2 | `No` | Checkbox (or Status) |
| 27 | Company | Text | 443 | 351 | 57 | — | Text |
| 28 | Occupation | Text | 439 | 249 | 45 | — | Text |
| 29 | Fax | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 30 | Office Phone | Phone | 242 | 238 | 17 | — | Phone |
| 31 | Office Phone Ext | Text | 2 | 2 | 4 | — | Text |
| 32 | Birthday | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 33 | Guardian Role (2) | Category | 820 | 6 | 15 | `Parent`, `Grandparent`, `Step Parent`, `Other` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 34 | Gender (2) | Category | 768 | 2 | 6 | `Male`, `Female` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 35 | Title (2) | Text | 2 | 2 | 6 | — | Text |
| 36 | First Name (2) | Text | 1194 | 662 | 15 | — | Text |
| 37 | Last Name (2) | Text | 1209 | 1066 | 24 | — | Text |
| 38 | Preferred Name / Phonetic (2) | Text | 36 | 36 | 60 | — | Text |
| 39 | Email (2) | Email | 960 | 960 | 35 | — | Email |
| 40 | Bulk Email Status (2) | Category | 79 | 2 | 18 | `Transactional Only`, `Single Opt-In` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 41 | Email 2 (2) | Email | 15 | 15 | 37 | — | Email |
| 42 | SMS Number (2) | Phone | 957 | 953 | 16 | — | Phone |
| 43 | Home Phone (2) | Phone | 87 | 87 | 14 | — | Phone |
| 44 | Address Same As Primary Contact | Yes / No | 2474 | 2 | 3 | `No` | Checkbox (or Status) |
| 45 | Address (2) | Text | 300 | 300 | 37 | — | Text |
| 46 | Address 2 (2) | Text | 40 | 12 | 17 | — | Text |
| 47 | City (2) | Category | 302 | 19 | 15 | `Arlington`, `Mclean`, `Falls Church`, `McLean` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 48 | State (2) | Category | 303 | 4 | 10 | `Virginia`, `New Mexico`, `Maryland`, `D.C.` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 49 | Zip Code (2) | Text | 302 | 40 | 10 | — | Text |
| 50 | Country (2) | Category | 274 | 1 | 13 | `United States` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 51 | Preferred Communication (2) | Text | 1 | 1 | 15 | — | Text |
| 52 | Deceased (2) | Yes / No | 2474 | 2 | 3 | `No` | Checkbox (or Status) |
| 53 | Company (2) | Text | 432 | 370 | 46 | — | Text |
| 54 | Occupation (2) | Text | 431 | 239 | 44 | — | Text |
| 55 | Fax (2) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 56 | Office Phone (2) | Phone | 195 | 191 | 21 | — | Phone |
| 57 | Office Phone Ext (2) | Text | 5 | 5 | 10 | — | Text |
| 58 | Birthday (2) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 59 | Guardian Role (3) | Category | 10 | 4 | 15 | `Parent`, `Au Pair / Nanny`, `Step Parent`, `Grandparent` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 60 | Gender (3) | Text | 9 | 2 | 6 | — | Text |
| 61 | Title (3) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 62 | First Name (3) | Text | 10 | 10 | 8 | — | Text |
| 63 | Last Name (3) | Text | 9 | 9 | 7 | — | Text |
| 64 | Preferred Name / Phonetic (3) | Text | 1 | 1 | 3 | — | Text |
| 65 | Email (3) | Email | 5 | 5 | 29 | — | Email |
| 66 | Bulk Email Status (3) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 67 | Email 2 (3) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 68 | SMS Number (3) | Phone | 6 | 6 | 13 | — | Phone |
| 69 | Home Phone (3) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 70 | Address (3) | Text | 2 | 2 | 22 | — | Text |
| 71 | Address 2 (3) | Text | 2 | 2 | 9 | — | Text |
| 72 | City (3) | Text | 1 | 1 | 9 | — | Text |
| 73 | State (3) | Text | 2 | 1 | 8 | — | Text |
| 74 | Zip Code (3) | Text | 2 | 2 | 7 | — | Text |
| 75 | Country (3) | Text | 2 | 1 | 13 | — | Text |
| 76 | Preferred Communication (3) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 77 | Deceased (3) | Yes / No | 2474 | 1 | 2 | `No` | Checkbox (or Status) |
| 78 | Company (3) | Text | 1 | 1 | 7 | — | Text |
| 79 | Occupation (3) | Text | 2 | 2 | 13 | — | Text |
| 80 | Fax (3) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 81 | Office Phone (3) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 82 | Birthday (3) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 83 | Guardian Role (4) | Text | 1 | 1 | 11 | — | Text |
| 84 | Gender (4) | Text | 1 | 1 | 4 | — | Text |
| 85 | Title (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 86 | First Name (4) | Text | 1 | 1 | 4 | — | Text |
| 87 | Last Name (4) | Text | 1 | 1 | 9 | — | Text |
| 88 | Preferred Name / Phonetic (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 89 | Email (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 90 | Bulk Email Status (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 91 | Email 2 (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 92 | SMS Number (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 93 | Home Phone (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 94 | Address (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 95 | Address 2 (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 96 | City (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 97 | State (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 98 | Zip Code (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 99 | Country (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 100 | Preferred Communication (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 101 | Deceased (4) | Yes / No | 2474 | 1 | 2 | `No` | Checkbox (or Status) |
| 102 | Company (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 103 | Occupation (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 104 | Fax (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 105 | Office Phone (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 106 | Birthday (4) | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 107 | Emergency Contact Name | Text | 443 | 440 | 31 | — | Text |
| 108 | Emergency Contact Relationship | Text | 430 | 70 | 16 | — | Text |
| 109 | Emergency Contact Phone | Phone | 443 | 440 | 17 | — | Phone |
| 110 | Emergency Contact Email | Email | 402 | 400 | 33 | — | Email |
| 111 | Emergency Contact Address | Long text | 433 | 426 | 64 | — | Long text |
| 112 | "In the event of an emergency where guardians cannot be contacted, Tutoring Club is authorized to secure whatever medical care is necessary for the safety and well-being of my student(s)." | Yes / No | 2474 | 2 | 3 | `No` | Checkbox (or Status) |
| 113 | Parent agrees to assume all costs incurred for emergency care. | Yes / No | 2474 | 2 | 3 | `No` | Checkbox (or Status) |
| 114 | Date emergency release signed | Date | 443 | 370 | 10 | `6-20-2022` | Date |
| 115 | Full Name of Parent / Guardian Submitting Form | Text | 430 | 429 | 27 | — | Text |
| 116 | Doctor | Text | 437 | 329 | 54 | — | Text |
| 117 | Doctors Phone | Phone | 436 | 180 | 18 | — | Phone |
| 118 | MCL Imported Notes | Long text | 260 | 218 | 129 | — | Long text |
| 119 | Image Consent | Category | 44 | 3 | 18 | `Don't use photo`, `Photo with name`, `Photo without name` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 120 | Review Solicitation Okay | Category | 417 | 3 | 6 | `Yes`, `Unsure`, `No` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 121 | Date of Review | Date | 3 | 3 | 10 | `11-29-2023` | Date |
| 122 | Sales Stage | Category | 13 | 3 | 14 | `Qualified Lead`, `Closed - Won`, `New Prospect` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 123 | Inquiry Method | Category | 1090 | 5 | 17 | `Web inquiry form`, `Web phone booking`, `Call`, `Walk-in` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 124 | How did you first hear about us? | Multi-select list | 1062 | 38 | 52 | `Referral (Friend)`, `Online (Google)`, `Drive By / Walk-in` … | Dropdown |
| 125 | Other - How did you first hear about us? | Long text | 20 | 20 | 180 | — | Long text |
| 126 | Marketing Source Details | Long text | 310 | 279 | 216 | — | Long text |
| 127 | Referred by (Person / Family Name) | Text | 340 | 318 | 90 | — | Text |
| 128 | Source Reported on Family Info Form | Multi-select list | 363 | 11 | 52 | `Drive By / Walk-in`, `Referral (teacher`, `counselor` … | Dropdown |
| 129 | TCM Import Notes | Text | 60 | 57 | 226 | — | Text |
| 130 | Date Added (Unix) | Unix timestamp | 2474 | 1763 | 10 | `1621231893` | Date (with time) |
| 131 | Contact ID | ID | 2474 | 2474 | 4 | — | Text (`ontraport_id`) |
| 132 | Unique ID | ID | 2474 | 2474 | 7 | — | Text (`ontraport_id`) |
| 133 | Date Modified | Date & time | 2474 | 1144 | 25 | `5-5-2023 07:19 PM (EST)` | Date (with time) |
| 134 | Date Modified (Unix) | Unix timestamp | 2474 | 1168 | 10 | `1683328768` | Date (with time) |
| 135 | Last Activity | Date & time | 1655 | 947 | 25 | `5-17-2021 02:11 AM (EST)` | Date (with time) |
| 136 | Last Activity (Unix) | Unix timestamp | 2474 | 971 | 10 | `0` | Date (with time) |
| 137 | Current Students Counter | Number | 2474 | 5 | 2 | `0` | Numbers |
| 138 | Your Initials | Category | 520 | 16 | 7 | `MSS`, `KC`, `LB`, `MCD` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 139 | Lead Stage | Category | 407 | 5 | 4 | `Hot`, `Warm`, `New`, `Cool` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 140 | Lead Status | Category | 407 | 3 | 7 | `Engaged`, `Silent`, `Dead` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 141 | Pipeline Stage | Category | 143 | 8 | 25 | `Inquiry Qualified`, `Inbound lead (Not booked)`, `Assessment`, `Practice test` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 142 | Pipeline Status | Category | 143 | 3 | 13 | `Pending`, `Done`, `Closed - Lost` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 143 | Form Field: Source Reported on Family Info Form | Multi-select list | 364 | 10 | 52 | `Drive By / Walk-in`, `Online-Google`, `Referral (teacher` … | Dropdown |
| 144 | SYS \| Unformatted Prefill Link | URL | 100 | 100 | 255 | — | Link |
| 145 | Student Full Name | Text | 32 | 31 | 13 | — | Text |
| 146 | Wedding Anniversary | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 147 | All Notes | Notes (merged) | 554 | 549 | 25138 | — | Updates |
| 148 | Note Author | Notes (merged) | 1055 | 26 | 265 | — | Updates |
| 149 | Note Created Date | Notes (merged) | 1071 | 542 | 346 | — | Updates |
| 150 | Note Date Modified | Notes (merged) | 1071 | 542 | 346 | — | Updates |
| 151 | Note Type | Notes (merged) | 1071 | 17 | 178 | — | Updates |
| 152 | Contact Tags | Long text | 1477 | 121 | 614 | — | Long text |

---

## Pipeline → `Leads_Pipeline` board

Source: `Data_Cleaning/Pipeline/output/Stage_4/Cleaned_Data.csv` · **1550 rows x 132 columns**

| # | Column | Data type | Filled | Distinct | Max length | Example | monday column |
|---|---|---|---|---|---|---|---|
| 1 | Owner | Category | 1549 | 2 | 17 | `Katherine Carroll`, `Michelle Scott` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 2 | Responsible Team Member | Category | 189 | 2 | 9 | `Katherine`, `Michelle` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 3 | Form Fill Initials | Category | 289 | 15 | 10 | `KC`, `MSS`, `SMR`, `GT` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 4 | Team Assist | Multi-select list | 14 | 4 | 15 | `Michelle`, `Amber`, `Katherine` … | Dropdown |
| 5 | Date & Time Initiated | Date & time | 377 | 344 | 25 | `5-21-2022 12:00 PM (EST)` | Date (with time) |
| 6 | Date & Time Initiated (Unix) | Unix timestamp | 1550 | 345 | 10 | `0` | Date (with time) |
| 7 | Calendly Booking Details | Long text | 338 | 337 | 918 | — | Long text |
| 8 | Are new forms needed? | Multi-select list | 206 | 7 | 30 | `yes`, `Yes`, `no` … | Dropdown |
| 9 | Lead Stage | Category | 1125 | 5 | 4 | `New`, `Cold`, `Hot`, `Warm` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 10 | Lead Status | Category | 1125 | 4 | 11 | `Engaged`, `Silent`, `Dead`, `Unreachable` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 11 | Pipeline Stage | Category | 1469 | 10 | 25 | `Did not proceed`, `Inbound lead (Not booked)`, `Enrolled`, `Lead call (Booked In)` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 12 | Pipeline Status | Category | 1515 | 4 | 13 | `Pending`, `Closed - Lost`, `Closed - Won`, `Done` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 13 | Primary Contact Guardian Role | Category | 970 | 6 | 12 | `Parent`, `Grandparent`, `Aunt / Uncle`, `Other` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 14 | Primary Contact First Name | Text | 1478 | 903 | 25 | — | Text |
| 15 | Primary Contact Last Name | Text | 1375 | 1168 | 23 | — | Text |
| 16 | Primary Contact Email | Email | 1469 | 1412 | 49 | — | Email |
| 17 | Primary Contact SMS Number | Phone | 1428 | 1366 | 14 | — | Phone |
| 18 | Primary Contact Home Phone | Phone | 175 | 156 | 14 | — | Phone |
| 19 | Primary Contact Address | Text | 667 | 612 | 37 | — | Text |
| 20 | Primary Contact Address 2 | Text | 94 | 28 | 17 | — | Text |
| 21 | Primary Contact City | Category | 769 | 36 | 17 | `Arlington`, `Mclean`, `Falls Church`, `Reston` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 22 | Primary Contact State | Category | 786 | 9 | 11 | `Virginia`, `Maryland`, `Distric`, `D.C.` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 23 | Primary Contact Zip Code | Text | 946 | 89 | 10 | — | Text |
| 24 | Primary Contact Country | Category | 883 | 3 | 13 | `United States`, `Unite`, `Philippines` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 25 | Primary Contact | Lookup (Primary Contact) | 1550 | 1470 | 93 | — | Connect boards → Family board |
| 26 | Secondary Contact Guardian Role | Category | 534 | 6 | 15 | `Parent`, `Grandparent`, `Step Parent`, `Au Pair / Nanny` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 27 | Secondary Contact First Name | Text | 663 | 398 | 15 | — | Text |
| 28 | Secondary Contact Last Name | Text | 650 | 546 | 19 | — | Text |
| 29 | Secondary Contact Email | Email | 533 | 488 | 33 | — | Email |
| 30 | Secondary Contact SMS Number | Phone | 502 | 453 | 16 | — | Phone |
| 31 | Secondary Contact Home Phone | Phone | 89 | 77 | 14 | — | Phone |
| 32 | Secondary Contact Address | Text | 319 | 284 | 37 | — | Text |
| 33 | Secondary Contact Address 2 | Text | 46 | 11 | 17 | — | Text |
| 34 | Secondary Contact City | Category | 321 | 18 | 15 | `Arlington`, `Mclean`, `Falls Church`, `McLean` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 35 | Secondary Contact State | Category | 322 | 3 | 8 | `Virginia`, `Maryland`, `D.C.` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 36 | Secondary Contact Zip | Text | 321 | 38 | 10 | — | Text |
| 37 | Secondary Contact Country | Category | 288 | 1 | 13 | `United States` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 38 | Secondary Contact Address Same As Primary Contact | Yes / No | 1550 | 2 | 3 | `No` | Checkbox (or Status) |
| 39 | How did you first hear about us? | Multi-select list | 771 | 33 | 52 | `Drive By / Walk-in`, `Referral (Friend)`, `Online (Google)` … | Dropdown |
| 40 | Other - How did you first hear about us? | Long text | 15 | 14 | 180 | — | Long text |
| 41 | Marketing Source Details | Long text | 314 | 261 | 216 | — | Long text |
| 42 | Referred by (Person / Family Name) | Text | 231 | 210 | 90 | — | Text |
| 43 | Imported Marketing Source | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 44 | Inquiry Method | Category | 1018 | 5 | 17 | `Web inquiry form`, `Web phone booking`, `Call`, `Walk-in` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 45 | Source Reported on Family Info Form | Multi-select list | 392 | 11 | 52 | `Drive By / Walk-in`, `Referral (teacher`, `counselor` … | Dropdown |
| 46 | Web Inquiry - Student Name | Long text | 751 | 721 | 78 | — | Long text |
| 47 | Web Inquiry - Grade levels | Long text | 579 | 104 | 309 | — | Long text |
| 48 | Web Inquiry - School | Long text | 274 | 216 | 1227 | — | Long text |
| 49 | Web Inquiry - Best time to call | Long text | 152 | 62 | 177 | — | Long text |
| 50 | Web Inquiry - Student notes | Long text | 655 | 431 | 1669 | — | Long text |
| 51 | Web Inquiry - Best time to call (old) | Text | 1 | 1 | 7 | — | Text |
| 52 | Potential Tutoring Recommendations | Long text | 214 | 183 | 623 | — | Long text |
| 53 | Price Quoted Assessment | Text | 225 | 44 | 74 | — | Text |
| 54 | Price Quoted Tuition | Text | 197 | 65 | 222 | — | Text |
| 55 | Preferred Start Date | Date | 17 | 17 | 10 | `6-25-2022` | Date |
| 56 | Recommended Next Steps | Long text | 218 | 199 | 623 | — | Long text |
| 57 | Date & Time of Next Steps | Date & time | 7 | 7 | 25 | `3-28-2023 02:00 PM (EST)` | Date (with time) |
| 58 | Date & Time of Next Steps (Unix) | Unix timestamp | 1550 | 8 | 10 | `0` | Date (with time) |
| 59 | Duration of Next Steps Meeting | Category | 17 | 5 | 11 | `30 minutes`, `45 minutes`, `60 minutes`, `90 minutes` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 60 | All Decision Makers Present? | Yes / No | 54 | 2 | 3 | `Yes` | Checkbox (or Status) |
| 61 | Who attended? (Check all that apply): | Text | 3 | 3 | 15 | — | Text |
| 62 | Mother | Yes / No | 1550 | 2 | 3 | `No` | Checkbox (or Status) |
| 63 | Father | Yes / No | 1550 | 2 | 3 | `No` | Checkbox (or Status) |
| 64 | Grandmother | Yes / No | 1550 | 1 | 2 | `No` | Checkbox (or Status) |
| 65 | Grandfather | Yes / No | 1550 | 1 | 2 | `No` | Checkbox (or Status) |
| 66 | Step-parent | Yes / No | 1550 | 2 | 3 | `No` | Checkbox (or Status) |
| 67 | Co-parent | Yes / No | 1550 | 1 | 2 | `No` | Checkbox (or Status) |
| 68 | Other | Yes / No | 1550 | 2 | 3 | `No` | Checkbox (or Status) |
| 69 | Other attendee(s) detail: | Text | 9 | 7 | 54 | — | Text |
| 70 | Decision Maker Additional Comments: | Text | 10 | 10 | 219 | — | Text |
| 71 | "If applicable, who was missing? (Check all that apply):" | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 72 | Mother (m) | Yes / No | 1550 | 2 | 3 | `No` | Checkbox (or Status) |
| 73 | Father (m) | Yes / No | 1550 | 2 | 3 | `No` | Checkbox (or Status) |
| 74 | Grandmother (m) | Yes / No | 1550 | 1 | 2 | `No` | Checkbox (or Status) |
| 75 | Grandfather (m) | Yes / No | 1550 | 1 | 2 | `No` | Checkbox (or Status) |
| 76 | Step-parent (m) | Yes / No | 1550 | 1 | 2 | `No` | Checkbox (or Status) |
| 77 | Co-parent (m) | Yes / No | 1550 | 1 | 2 | `No` | Checkbox (or Status) |
| 78 | Other (m) | Yes / No | 1550 | 1 | 2 | `No` | Checkbox (or Status) |
| 79 | Other missing detail: | Text | 2 | 2 | 37 | — | Text |
| 80 | "If applicable, what was the reason given for the missing decision maker(s)?" | Text | 6 | 4 | 19 | — | Text |
| 81 | Missing Decision Maker Additional Comments: | Text | 2 | 2 | 77 | — | Text |
| 82 | Checked Student's Grades? | Yes / No | 23 | 2 | 3 | `No` | Checkbox (or Status) |
| 83 | Student Present? | Category | 55 | 3 | 12 | `Yes`, `Not Required`, `No` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 84 | "If applicable, what was the reason given for missing student?" | Text | 3 | 3 | 89 | — | Text |
| 85 | Meeting Lead: | Category | 19 | 2 | 9 | `Katherine`, `Michelle` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 86 | Who else attended / visited? (Check all that apply): | Text | 1 | 1 | 5 | — | Text |
| 87 | Planned Packages to Recommend | Text | 48 | 35 | 137 | — | Text |
| 88 | Highest Package Value | Currency | 1550 | 17 | 10 | `$0.00` | Numbers (unit `$`) |
| 89 | Highest Planned Hours to Recommend | Number | 1550 | 6 | 3 | `0` | Numbers |
| 90 | Packages or MTM Schedule Recommended at Meeting | Text | 51 | 44 | 162 | — | Text |
| 91 | Highest Value of Packages Recommended | Currency | 1550 | 24 | 10 | `$0.00` | Numbers (unit `$`) |
| 92 | Highest Hours Recommended | Number | 1550 | 10 | 3 | `0` | Numbers |
| 93 | Lowest Hours Recommended: | Number | 1550 | 11 | 3 | `0` | Numbers |
| 94 | "If changed, enter reason" | Long text | 24 | 24 | 278 | — | Long text |
| 95 | Recommended Frequency | Category | 22 | 7 | 17 | `4 hours per week`, `2 hours per week`, `5 hours per week`, `8 hours per week` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 96 | Package Purchased | Category | 61 | 20 | 30 | `Prepay (96 hours)`, `Prepay (64 hours)`, `Month-to-month (2 hours/week`, `YTS (128 hours)` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 97 | Purchased Package Value | Currency | 1550 | 41 | 10 | `$0.00` | Numbers (unit `$`) |
| 98 | Hours Purchased | Number | 1550 | 24 | 3 | `0` | Numbers |
| 99 | YTS Denial? | Yes / No | 15 | 2 | 3 | `No` | Checkbox (or Status) |
| 100 | Extra Incentive Offered? | Yes / No | 26 | 2 | 3 | `Yes` | Checkbox (or Status) |
| 101 | "If yes, what led to it being offered?" | Long text | 14 | 14 | 350 | — | Long text |
| 102 | What was the extra incentive offered? | Category | 15 | 3 | 22 | `Other`, `5% Additional Discount`, `10% Free Hours` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 103 | "Other" extra incentive details: | Text | 16 | 16 | 94 | — | Text |
| 104 | Did that incentive lead to a closed sale? | Category | 15 | 3 | 7 | `Yes`, `No`, `Not Yet` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 105 | Finalized Frequency | Category | 33 | 6 | 16 | `2 hours per week`, `4 hours per week`, `3 hours per week`, `1 hour per week` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 106 | Reason Did Not Proceed | Text | 82 | 44 | 155 | — | Text |
| 107 | Reason Did Not Proceed Details | Text | 19 | 19 | 255 | — | Text |
| 108 | Date & Time Completed | Date & time | 21 | 21 | 25 | `6-20-2023 05:56 PM (EST)` | Date (with time) |
| 109 | Date & Time Completed (Unix) | Unix timestamp | 1550 | 22 | 10 | `0` | Date (with time) |
| 110 | Automations | Long text | 1543 | 49 | 383 | — | Long text |
| 111 | Pipeline Tags | Multi-select list | 327 | 7 | 130 | `20220408 - Pipeline Impo`, `20220601 - McLean Day Ma`, `20220408 - Pipeline Impo` … | Dropdown |
| 112 | TCM Lead Number | Number | 1 | 1 | 6 | `2794.0` | Numbers |
| 113 | TCM Entry Number | Number | 185 | 185 | 6 | `3030.0` | Numbers |
| 114 | Imported Inquiry Method | Category | 129 | 3 | 10 | `Web Lead`, `Walk-in`, `Phone Call` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 115 | TCM Import Notes | Long text | 64 | 33 | 310 | — | Long text |
| 116 | TCM Import All Notes | Long text | 24 | 24 | 627 | — | Long text |
| 117 | TCM Last Notes | Long text | 17 | 17 | 1798 | — | Long text |
| 118 | ID | ID | 1550 | 1550 | 4 | — | Text (`ontraport_id`) |
| 119 | Unique ID | ID | 1550 | 1550 | 7 | — | Text (`ontraport_id`) |
| 120 | Date Modified | Date & time | 1550 | 1346 | 25 | `4-7-2022 06:51 PM (EST)` | Date (with time) |
| 121 | Date Modified (Unix) | Unix timestamp | 1550 | 1427 | 10 | `1654065264` | Date (with time) |
| 122 | Date Added | Date & time | 1549 | 1466 | 25 | `4-7-2022 06:51 PM (EST)` | Date (with time) |
| 123 | Date Added (Unix) | Unix timestamp | 1550 | 1473 | 10 | `1649371874` | Date (with time) |
| 124 | Last Activity | Date & time | 81 | 4 | 24 | `4-7-2022 06:51 PM (EST)` | Date (with time) |
| 125 | Last Activity (Unix) | Unix timestamp | 1550 | 5 | 10 | `0` | Date (with time) |
| 126 | Package Agreed (old) | Text | 10 | 8 | 29 | — | Text |
| 127 | Last Note | Long text (> 2,000 chars) | 589 | 555 | 7565 | — | Long text (truncate) or Update |
| 128 | All Notes | Notes (merged) | 613 | 609 | 10899 | — | Updates |
| 129 | Note Author | Notes (merged) | 858 | 35 | 204 | — | Updates |
| 130 | Note Created Date | Notes (merged) | 858 | 630 | 275 | — | Updates |
| 131 | Note Date Modified | Notes (merged) | 858 | 630 | 275 | — | Updates |
| 132 | Note Type | Notes (merged) | 858 | 25 | 146 | — | Updates |

---

## Students → `Student_Database` board

Source: `Data_Cleaning/Students/output/Stage_4/Cleaned_Data.csv` · **2404 rows x 460 columns**

| # | Column | Data type | Filled | Distinct | Max length | Example | monday column |
|---|---|---|---|---|---|---|---|
| 1 | Family Information & Emergency Release Form | URL | 2355 | 1782 | 349 | — | Link |
| 2 | Student Information Form | URL | 2403 | 2403 | 210 | — | Link |
| 3 | Enrollment Consents & Acknowledgements | URL | 2403 | 2403 | 229 | — | Link |
| 4 | First Name | Text | 2374 | 1209 | 28 | — | Text |
| 5 | Last Name | Text | 2364 | 1568 | 27 | — | Text |
| 6 | Preferred Name / Phonetic | Text | 186 | 164 | 60 | — | Text |
| 7 | Grade Level | Multi-select list | 2259 | 31 | 49 | `College Graduate`, `11`, `College Junior` … | Dropdown |
| 8 | DOB | Date | 1327 | 1176 | 10 | `11-26-2003` | Date |
| 9 | Pronouns | Text | 2 | 2 | 12 | — | Text |
| 10 | Gender | Category | 2101 | 2 | 6 | `Male`, `Female` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 11 | SMS Number | Phone | 185 | 185 | 13 | — | Phone |
| 12 | Bulk SMS Status | Category | 2404 | 2 | 12 | `Unsubscribed`, `Opt-In` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 13 | Email | Email | 332 | 332 | 38 | — | Email |
| 14 | Bulk Email Status | Category | 2404 | 3 | 31 | `Single Opt-in`, `Transactional and personal o`, `Unconfirmed` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 15 | Primary Contact | Lookup (Primary Contact) | 2404 | 1802 | 92 | — | Connect boards → Family board |
| 16 | ABC Family Category | Category | 150 | 3 | 1 | `A`, `B`, `C` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 17 | Student Success Coach | Category | 73 | 3 | 8 | `Grace T`, `Jan G`, `Amber CV` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 18 | Academic Coach | Category | 164 | 2 | 7 | `Grace T`, `Jan G` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 19 | Student Status | Category | 2404 | 7 | 19 | `Past Student`, `Lost`, `Lead`, `Graduate` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 20 | Priority Student | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 21 | Student Has Anxiety? | Yes / No | 3 | 1 | 3 | `Yes` | Checkbox (or Status) |
| 22 | Student Has Depression? | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 23 | 10a. Is student currently in any special placement in school? | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 24 | 10b. Description of placement | Text | 112 | 64 | 109 | — | Text |
| 25 | IEP or 504 Plan? | Category | 136 | 4 | 12 | `IEP`, `504 Plan`, `Unsure`, `In the works` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 26 | IEP / 504 Accommodations | Long text | 199 | 193 | 1433 | — | Long text |
| 27 | For Test Prep Students: Does your student receive extended time? Please enter details of the extended time here. | Text | 47 | 40 | 174 | — | Text |
| 28 | School Name | Text | 2044 | 131 | 55 | — | Text |
| 29 | School - Other | Text | 224 | 169 | 63 | — | Text |
| 30 | School District | Category | 1712 | 15 | 33 | `FCPS`, `APS`, `Private`, `FCCPS` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 31 | Teacher Name | Text | 119 | 104 | 29 | — | Text |
| 32 | School Phone | Phone | 6 | 3 | 12 | — | Phone |
| 33 | Principal Name | Text | 138 | 73 | 21 | — | Text |
| 34 | Where would you like your student to be academically? | Multi-select list | 558 | 3 | 33 | `Advanced`, `Proficient (grade level`, `average)` … | Dropdown |
| 35 | In which of the following areas do you feel your student needs improvement? | Multi-select list | 468 | 41 | 90 | `Study skills`, `Test-taking skills`, `Organizational skills` … | Dropdown |
| 36 | How would you describe your student's self-motivation? | Category | 555 | 4 | 13 | `Average`, `High`, `Below average`, `Very low` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 37 | Family goals | Long text | 546 | 540 | 812 | — | Long text |
| 38 | How you best describe your student's attitude towards school? | Category | 555 | 4 | 17 | `Somewhat positive`, `Very positive`, `Somewhat negative`, `Very negative` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 39 | Have any of the following ever been a concern in school for your student? | Multi-select list | 271 | 12 | 79 | `Lack of attention`, `Doesn't turn in homework`, `Shy or withdrawn` … | Dropdown |
| 40 | Would your student benefit from an organizational session? | Text | 540 | 2 | 74 | — | Text |
| 41 | 9. Type of learner | Multi-select list | 273 | 9 | 27 | `Visual`, `Auditory`, `Kinesthetic` … | Dropdown |
| 42 | "1a. Any vision, speech or hearing problems?" | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 43 | 1b. Explanation | Long text | 101 | 61 | 375 | — | Long text |
| 44 | 2a. Should student wear glasses in tutoring? | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 45 | 2b. Explanation | Text | 85 | 45 | 137 | — | Text |
| 46 | 3a. Any allergies? | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 47 | 3b. Explanation | Text | 131 | 81 | 76 | — | Text |
| 48 | 4a. Any early childhood health problems? | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 49 | 4b. Explanation | Text | 67 | 29 | 134 | — | Text |
| 50 | 5a. Any current health problems? | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 51 | 5b. Explanation | Text | 80 | 35 | 85 | — | Text |
| 52 | 6a. Currently on any medication? | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 53 | 6b. Explanation | Text | 126 | 88 | 78 | — | Text |
| 54 | 7a. Has student ever had psychological or neurological evaluation? | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 55 | 7b. When | Text | 139 | 100 | 255 | — | Text |
| 56 | 7c. By whom? | Text | 121 | 105 | 167 | — | Text |
| 57 | 7d. Please explain why your student had a psychological or neurological evaluation. | Long text | 118 | 107 | 285 | — | Long text |
| 58 | "8a. If yes to #7, what learning differences did it uncover?" | Multi-select list | 212 | 67 | 239 | `ADD/ADHD (Combined)`, `ADD/ADHD (Inattentive)`, `Executive Functioning` … | Dropdown |
| 59 | 8b. Other | Long text | 94 | 79 | 787 | — | Long text |
| 60 | Primary Contact First Name | Text | 2371 | 1009 | 21 | — | Text |
| 61 | Primary Contact Last Name | Text | 2347 | 1531 | 23 | — | Text |
| 62 | Primary Preferred Name / Phonetic | Text | 116 | 81 | 60 | — | Text |
| 63 | Primary Contact Role | Category | 1735 | 6 | 12 | `Parent`, `Aunt / Uncle`, `Grandparent`, `Other` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 64 | Primary Contact Gender | Category | 1596 | 2 | 6 | `Female`, `Male` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 65 | Primary Contact Email | Email | 2300 | 1728 | 39 | — | Email |
| 66 | Primary Contact SMS Number | Phone | 2208 | 1651 | 14 | — | Phone |
| 67 | Primary Contact Home Phone | Phone | 555 | 371 | 15 | — | Phone |
| 68 | Secondary Contact First Name | Text | 1635 | 650 | 15 | — | Text |
| 69 | Secondary Contact Last Name | Text | 1649 | 1047 | 24 | — | Text |
| 70 | Secondary Preferred Name / Phonetic | Text | 51 | 36 | 60 | — | Text |
| 71 | Secondary Contact Role | Category | 1172 | 6 | 15 | `Parent`, `Step Parent`, `Grandparent`, `Aunt / Uncle` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 72 | Secondary Contact Gender | Category | 1106 | 2 | 6 | `Male`, `Female` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 73 | Secondary Contact Email | Email | 1338 | 946 | 35 | — | Email |
| 74 | Secondary Contact SMS Number | Phone | 1330 | 934 | 16 | — | Phone |
| 75 | Secondary Contact Home Phone | Phone | 128 | 87 | 14 | — | Phone |
| 76 | Au Pair / Nanny Name | Text | 65 | 45 | 24 | — | Text |
| 77 | Au Pair / Nanny Email | Email | 34 | 25 | 33 | — | Email |
| 78 | Au Pair / Nanny SMS | Phone | 60 | 44 | 14 | — | Phone |
| 79 | Family Emergency Contact Name | Text | 642 | 439 | 31 | — | Text |
| 80 | Family Emergency Contact Relationship | Text | 621 | 70 | 16 | — | Text |
| 81 | Family Emergency Contact Phone | Phone | 642 | 440 | 17 | — | Phone |
| 82 | Family Emergency Contact Email | Email | 575 | 400 | 33 | — | Email |
| 83 | Family Emergency Contact Address | Long text | 629 | 425 | 64 | — | Long text |
| 84 | Family Emergency Contact Medical Care Authorization | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 85 | Family Emergency Contact Assumed Costs | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 86 | Family Emergency Contact Date Signed | Date | 642 | 369 | 10 | `6-20-2022` | Date |
| 87 | Family Emergency Contact Doctor | Text | 635 | 329 | 54 | — | Text |
| 88 | Family Emergency Contact Doctors Phone | Phone | 632 | 180 | 18 | — | Phone |
| 89 | "By checking this box, I certify that I have carefully read, understand, and agree to the terms of the Tutoring Club of McLean Membership Policies and Ins & Outs and that I will follow the policies set forth in this document. Of particular note are the fol" | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 90 | I understand that I must provide a 15-DAY WRITTEN NOTICE VIA EMAIL to SchedulingNVA@TutoringClub.com prior to terminating or holding Tutoring Club enrollment to allow for new scheduling. I understand that a fee equal to one half month’s tuition will be ch | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 91 | "I understand that, with the exception of a student illness, I must provide a minimum of 48-hours advanced notification to SchedulingNVA@TutoringClub.com in order to excuse an absence and that without this notification, or if given less than 48-hours prior" | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 92 | "I understand that if my student is exhibiting any signs of illness, I will respect TC’s community and keep them home for the safety of others. I also agree that if my student is sick, I will send an email to SchedulingNVA@TutoringClub.com no less than two" | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 93 | "I understand that this list is not all inclusive of Tutoring Club’s Membership Policies and I have read, understand, and agree to all of the terms in the policies document." | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 94 | "By checking this box, I certify that my student has carefully read, understands, and agrees to the Student Agreement terms of the Tutoring Club of McLean Membership Policies and Ins & Outs and that my student will follow the policies set forth in this doc" | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 95 | "By checking this box, I certify that in witness whereof, I, intending to be legally bound, has/have executed the below Assumption of Risk and Waiver of Liability." | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 96 | Assumption of Risk and Waiver of Liability checkbox date | Date | 488 | 321 | 10 | `5-31-2023` | Date |
| 97 | "(If Applicable) By checking this box, I certify that I have carefully read and reviewed Tutoring Club's Recommended Personalized Starting Game Plan, including future recommended courses, for my student. I understand that these are simply recommendations b" | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 98 | "(If Applicable) Successful tutoring is only accomplished by setting reasonable expectations. By checking this box, I certify that I have carefully read and understand Tutoring Club's Progress Estimator guidelines and understand that our results may vary. " | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 99 | "(If Applicable) By checking this box, I hereby acknowledge that I have enrolled in the Monthly Pay Tuition Plan and authorize Tutoring Club of McLean to automatically charge each month’s tuition to my credit card on the first of each month." | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 100 | "By checking this box, I understand that if I have any questions about these documents or membership policies, I should contact Tutoring Club’s Scheduling Admin, Student Success Coach, or Enrollment Director." | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 101 | "By checking this box, I certify that I give permission to receive text messages from Tutoring Club of McLean. As part of this consent, I represent and warrant the following: (1) Tutoring Club of McLean may send text messages in various formats and with va" | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 102 | "By checking this box, I certify that I give my permission for my child’s/children’s image, with first name, to be printed in promotional materials and/or posted on a website or social network page associated with Tutoring Club of McLean." | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 103 | "By checking this box, I certify that I give my permission for my child’s/children’s image, without name, to be printed in promotional materials and/or posted on a website or social network page associated with Tutoring Club of McLean." | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 104 | "By checking this box, I certify that I do not give permission for my child’s/children’s image to be printed in promotional materials and/or posted on a website or social network page associated with Tutoring Club of McLean." | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 105 | Full Name of Parent / Guardian Submitting Form | Text | 488 | 385 | 32 | — | Text |
| 106 | Date Enrollment Consents & Acknowledgements Submitted | Date | 488 | 322 | 10 | `5-31-2023` | Date |
| 107 | First Day | Date | 464 | 358 | 10 | `2-5-2024` | Date |
| 108 | Start Date 2 | Date | 157 | 136 | 10 | `6-20-2022` | Date |
| 109 | Start Date 3 | Date | 61 | 56 | 10 | `9-2-2025` | Date |
| 110 | Start Date 4 | Date | 31 | 30 | 10 | `7-12-2019` | Date |
| 111 | Start Date 5 | Date | 13 | 13 | 9 | `7-7-2025` | Date |
| 112 | Start Date 6 | Date | 4 | 4 | 9 | `8-26-2025` | Date |
| 113 | Start Date 7 | Date | 3 | 3 | 8 | `9-9-2026` | Date |
| 114 | Start Date 8 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 115 | Start Date 9 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 116 | Start Date 10 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 117 | Last Day | Date | 1097 | 743 | 10 | `3-14-2020` | Date |
| 118 | End Date 2 | Date | 152 | 135 | 10 | `6-18-2026` | Date |
| 119 | End Date 3 | Date | 85 | 77 | 10 | `6-16-2026` | Date |
| 120 | End Date 4 | Date | 25 | 23 | 10 | `6-6-2024` | Date |
| 121 | End Date 5 | Date | 14 | 14 | 10 | `8-12-2025` | Date |
| 122 | End Date 6 | Date | 5 | 5 | 9 | `6-17-2026` | Date |
| 123 | End Date 7 | Date | 2 | 2 | 8 | `5-1-2024` | Date |
| 124 | End Date 8 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 125 | End Date 9 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 126 | End Date 10 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 127 | Reason Left | Multi-select list | 338 | 17 | 91 | `End of the school year`, `Finished test prep`, `Activities schedule conf` … | Dropdown |
| 128 | Reason Left 2 | Multi-select list | 83 | 14 | 91 | `End of the school year`, `End of the summer (summe`, `Finished original game p` … | Dropdown |
| 129 | Reason Left 3 | Multi-select list | 31 | 8 | 51 | `End of the school year`, `Activities schedule conf`, `End of the summer (summe` … | Dropdown |
| 130 | Reason Left 4 | Text | 11 | 6 | 47 | — | Text |
| 131 | Reason Left 5 | Text | 6 | 4 | 46 | — | Text |
| 132 | Reason Left 6 | Text | 3 | 3 | 29 | — | Text |
| 133 | Reason Left 7 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 134 | Reason Left 8 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 135 | Reason Left 9 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 136 | Reason Left 10 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 137 | Reason Student Left | Multi-select list | 78 | 22 | 91 | `End of the school year`, `Finished test prep`, `End of the summer (summe` … | Dropdown |
| 138 | More Information | Long text | 152 | 91 | 355 | — | Long text |
| 139 | Assessment 1 Type | Category | 339 | 11 | 33 | `Full`, `Trial Session`, `Partial: Reading Only`, `Partial: Math and Reading On` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 140 | Assessment 1 | Date & time | 227 | 220 | 25 | `1-13-2024 09:30 AM (EST)` | Date (with time) |
| 141 | Assessment 1 (Unix) | Unix timestamp | 2404 | 221 | 10 | `0` | Date (with time) |
| 142 | Assessment 1 Duration | Category | 273 | 8 | 11 | `60 minutes`, `120 minutes`, `90 minutes`, `30 minutes` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 143 | Assessment 2 Type | Category | 30 | 6 | 30 | `Practice SAT`, `Practice ACT`, `Trial Session`, `Practice Test - Other` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 144 | Assessment 2 | Date & time | 10 | 10 | 25 | `2-3-2024 09:30 AM (EST)` | Date (with time) |
| 145 | Assessment 2 (Unix) | Unix timestamp | 2404 | 11 | 10 | `0` | Date (with time) |
| 146 | Assessment 2 Duration | Text | 13 | 7 | 11 | — | Text |
| 147 | Assessment 3 Type | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 148 | Assessment 3 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 149 | Assessment 3 (Unix) | Unix timestamp | 2404 | 1 | 1 | `0` | Date (with time) |
| 150 | Assessment 4 Type | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 151 | Assessment 4 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 152 | Assessment 4 (Unix) | Unix timestamp | 2404 | 1 | 1 | `0` | Date (with time) |
| 153 | Game Plan Meeting | Date & time | 182 | 171 | 25 | `1-16-2024 07:30 PM (EST)` | Date (with time) |
| 154 | Game Plan Meeting (Unix) | Unix timestamp | 2404 | 172 | 10 | `0` | Date (with time) |
| 155 | Game Plan Meeting Duration | Category | 172 | 5 | 11 | `60 minutes`, `45 minutes`, `90 minutes`, `30 minutes` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 156 | This Week | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 157 | Next Week | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 158 | Within 7-14 Days | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 159 | Within 30 Days | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 160 | Summer | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 161 | Fall | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 162 | Winter | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 163 | Spring | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 164 | Unsure | Yes / No | 2404 | 2 | 3 | `No` | Checkbox (or Status) |
| 165 | Desired Start Automation - Do Not Touch | Category | 142 | 24 | 54 | `Summer`, `Within 7-14 Days`, `Next Week; Within 7-14 Days`, `This Week` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 166 | Enrolled | Date | 786 | 583 | 10 | `9-3-2020` | Date |
| 167 | Did Not Enroll | Date | 3 | 3 | 10 | `10-17-2019` | Date |
| 168 | First TLC Meeting | Date & time | 3 | 3 | 25 | `11-30-2022 12:41 AM (EST)` | Date (with time) |
| 169 | First TLC Meeting (Unix) | Unix timestamp | 2404 | 4 | 10 | `0` | Date (with time) |
| 170 | First TLC Meeting Duration | Text | 2 | 1 | 10 | — | Text |
| 171 | Family Image Consent | Category | 75 | 3 | 18 | `Don't use photo`, `Photo with name`, `Photo without name` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 172 | Family Review Solicitation Okay | Category | 640 | 3 | 6 | `Yes`, `Unsure`, `No` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 173 | Family Date of Review | Date | 5 | 3 | 10 | `10-13-2025` | Date |
| 174 | Family How did you first hear about us? | Multi-select list | 1452 | 37 | 52 | `Referral (Friend)`, `Online (Google)`, `Drive By / Walk-in` … | Dropdown |
| 175 | Family Other - How did you first hear about us | Long text | 32 | 18 | 180 | — | Long text |
| 176 | Family Marketing Source Details | Long text | 408 | 276 | 216 | — | Long text |
| 177 | Family Referred by (Person / Family Name) | Text | 493 | 316 | 90 | — | Text |
| 178 | Family Imported Marketing Source | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 179 | Inquiry Method | Category | 896 | 5 | 17 | `Web inquiry form`, `Call`, `Web phone booking`, `Walk-in` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 180 | Primary Contact Source Reported on Family Info Form | Multi-select list | 524 | 11 | 52 | `Drive By / Walk-in`, `Referral (teacher`, `counselor` … | Dropdown |
| 181 | Preferred Class Location | Category | 591 | 3 | 9 | `In-Person`, `Both`, `Online` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 182 | PL: Student Concerns / Needs | Long text (> 2,000 chars) | 620 | 615 | 4794 | — | Long text (truncate) or Update |
| 183 | PL: Potential Tutoring Recommendations | Long text | 529 | 434 | 627 | — | Long text |
| 184 | PL: Price Quoted Assessment | Text | 557 | 119 | 147 | — | Text |
| 185 | PL: Price Quoted Tuition | Text | 526 | 254 | 231 | — | Text |
| 186 | PL: Recommended Next Steps | Long text | 484 | 426 | 758 | — | Long text |
| 187 | PL: Duration of Next Steps Meeting | Category | 52 | 5 | 11 | `60 minutes`, `90 minutes`, `120 minutes`, `30 minutes` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 188 | PL: Date & Time of Next Steps | Date & time | 37 | 34 | 25 | `10-14-2026 06:10 PM (EST)` | Date (with time) |
| 189 | PL: Date & Time of Next Steps (Unix) | Unix timestamp | 2404 | 35 | 10 | `0` | Date (with time) |
| 190 | PL: Are new forms needed? | Multi-select list | 630 | 7 | 30 | `Yes`, `yes`, `no` … | Dropdown |
| 191 | Automations | Long text | 2404 | 289 | 678 | — | Long text |
| 192 | Student Tags | Long text | 1582 | 68 | 362 | — | Long text |
| 193 | MCL Lead Number | Number | 905 | 905 | 6 | `1091.0` | Numbers |
| 194 | TCM Entry Number | Number | 214 | 214 | 6 | `3159.0` | Numbers |
| 195 | High Priority | Yes / No | 17 | 1 | 1 | `Y` | Checkbox (or Status) |
| 196 | Subjects Needed | Multi-select list | 156 | 43 | 45 | `TBD`, `Test Prep`, `TC Reading/Writing/Math` … | Dropdown |
| 197 | Total Hours to Goal | Text | 2 | 1 | 5 | — | Text |
| 198 | Goal Level / Score (to reach) | Text | 1 | 1 | 7 | — | Text |
| 199 | TCM Imported Notes | Long text | 201 | 158 | 260 | — | Long text |
| 200 | Link with pipeline | Number | 2404 | 224 | 3 | `0` | Numbers |
| 201 | Current Program | Text | 159 | 90 | 42 | — | Text |
| 202 | Program / Subject | Text | 4 | 4 | 7 | — | Text |
| 203 | Program Start Date | Date | 4 | 4 | 10 | `9-17-2020` | Date |
| 204 | Date First Contacted TCM | Date | 1241 | 821 | 10 | `6-7-2016` | Date |
| 205 | Notes | Long text (> 2,000 chars) | 135 | 135 | 2535 | — | Long text (truncate) or Update |
| 206 | ST. | Number | 716 | 716 | 6 | `483.0` | Numbers |
| 207 | Prospect Number | Number | 2404 | 531 | 3 | `0` | Numbers |
| 208 | Form Fill Initials | Text | 1 | 1 | 2 | — | Text |
| 209 | ID | ID | 2404 | 2404 | 4 | — | Text (`ontraport_id`) |
| 210 | Unique ID | ID | 2404 | 2404 | 7 | — | Text (`ontraport_id`) |
| 211 | Owner | Category | 2404 | 4 | 17 | `Michelle Scott`, `Administrator`, `Katherine Carroll`, `Karry Wang` | Status (≤40 labels, ≤30 chars) / Dropdown |
| 212 | Date Modified | Date & time | 2403 | 794 | 25 | `5-24-2023 03:10 AM (EST)` | Date (with time) |
| 213 | Date Modified (Unix) | Unix timestamp | 2404 | 1808 | 10 | `1684912712` | Date (with time) |
| 214 | Student Identifier | Email | 655 | 655 | 43 | — | Email |
| 215 | Date Added | Date & time | 2404 | 966 | 25 | `5-17-2021 02:11 AM (EST)` | Date (with time) |
| 216 | Date Added (Unix) | Unix timestamp | 2404 | 1016 | 10 | `1621231892` | Date (with time) |
| 217 | Last Activity | Date & time | 2125 | 785 | 25 | `5-17-2021 02:11 AM (EST)` | Date (with time) |
| 218 | Last Activity (Unix) | Unix timestamp | 2404 | 811 | 10 | `1621231892` | Date (with time) |
| 219 | New Pipeline | Yes / No | 2404 | 1 | 2 | `No` | Checkbox (or Status) |
| 220 | Date Student Added | Date | 1 | 1 | 9 | `1-14-2021` | Date |
| 221 | Student Pipeline relationship ID | Number | 2404 | 251 | 3 | `0` | Numbers |
| 222 | Signed A and C | Yes / No | 442 | 2 | 3 | `Yes` | Checkbox (or Status) |
| 223 | SYS \| Unformatted Prefill URL | URL | 368 | 368 | 182 | — | Link |
| 224 | SYS \| Unformatted Student Info | URL | 7 | 7 | 171 | — | Link |
| 225 | Preferred Class Location (OLD) | Multi-select list | 76 | 3 | 16 | `In-person`, `Online` … | Dropdown |
| 226 | Student Number | Number | 2404 | 710 | 4 | `0` | Numbers |
| 227 | Lead Number | Number | 2404 | 1133 | 4 | `0` | Numbers |
| 228 | (OLD) How did you first hear about us? | Category | 163 | 21 | 33 | `Online (Google)`, `Sibling of Current / Past St`, `Referral (Friend)`, `Drive By / Walk-in` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 229 | (OLD) Other - How did you first hear about us | Text | 12 | 10 | 52 | — | Text |
| 230 | (OLD) Imported Marketing Source | Text | 752 | 389 | 79 | — | Text |
| 231 | (OLD) Referrer Details | Text | 8 | 6 | 38 | — | Text |
| 232 | (OLD) Inquiry Method | Category | 23 | 5 | 17 | `Web inquiry form`, `Call`, `Web phone booking`, `Email` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 233 | (OLD) Name of Referrer | Text | 84 | 73 | 85 | — | Text |
| 234 | Image Consent | Text | 2 | 2 | 18 | — | Text |
| 235 | Date of Review | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 236 | Assessment 1 old | Date | 509 | 401 | 10 | `6-22-2016` | Date |
| 237 | Assessment 2 old | Date | 3 | 3 | 9 | `6-4-2022` | Date |
| 238 | Assessment 3 old | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 239 | Assessment 4 old | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 240 | When do they want to start | Category | 16 | 5 | 16 | `Within 7-14 Days`, `Within 30 Days`, `This Week`, `Next Week` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 241 | Assessment 1 Duration (text) | Category | 88 | 5 | 11 | `60 minutes`, `90 minutes`, `30 minutes`, `120 minutes` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 242 | Assessment 2 Duration (text) | Text | 2 | 2 | 11 | — | Text |
| 243 | Game Plan Meeting Duration (text) | Category | 65 | 5 | 13 | `45 minutes`, `60 minutes`, `90 minutes`, `30 minutes` … | Status (≤40 labels, ≤30 chars) / Dropdown |
| 244 | First TLC Meeting Duration (text) | Text | 1 | 1 | 10 | — | Text |
| 245 | !Test for ticket 656999 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 246 | Last Note | Long text (> 2,000 chars) | 724 | 627 | 7565 | — | Long text (truncate) or Update |
| 247 | All Notes | Notes (merged) | 729 | 656 | 9796 | — | Updates |
| 248 | Note Author | Notes (merged) | 1538 | 27 | 253 | — | Updates |
| 249 | Note Created Date | Notes (merged) | 1538 | 525 | 351 | — | Updates |
| 250 | Note Date Modified | Notes (merged) | 1538 | 526 | 351 | — | Updates |
| 251 | Note Type | Notes (merged) | 1538 | 17 | 163 | — | Updates |
| 252 | Current SAT Test Date | Date | 13 | 6 | 9 | `3-11-2023` | Date |
| 253 | Current ACT Test Date | Date | 4 | 4 | 9 | `6-10-2023` | Date |
| 254 | Current PSAT Test Date | Date | 1 | 1 | 9 | `3-24-2023` | Date |
| 255 | TEST DATE - Pr.SAT 1 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 256 | Composite Score - Pr.SAT 1 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 257 | Composite Percentile - Pr.SAT 1 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 258 | Reading & Writing - Pr.SAT 1 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 259 | Math - Pr.SAT 1 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 260 | Notes - Pr.SAT 1 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 261 | TEST DATE - Pr.SAT 2 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 262 | Composite Score - Pr.SAT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 263 | Composite Percentile - Pr.SAT 2 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 264 | Reading & Writing - Pr.SAT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 265 | Math - Pr.SAT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 266 | Notes - Pr.SAT 2 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 267 | TEST DATE - Pr.SAT 3 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 268 | Composite Score - Pr.SAT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 269 | Composite Percentile - Pr.SAT 3 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 270 | Reading & Writing - Pr.SAT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 271 | Math - Pr.SAT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 272 | Notes - Pr.SAT 3 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 273 | TEST DATE - Pr.SAT 4 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 274 | Composite Score - Pr.SAT 4 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 275 | Composite Percentile - Pr.SAT 4 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 276 | Reading & Writing - Pr.SAT 4 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 277 | Math - Pr.SAT 4 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 278 | Notes - Pr.SAT 4 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 279 | TEST DATE - Pr.SAT 5 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 280 | Composite Score - Pr.SAT 5 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 281 | Composite Percentile - Pr.SAT 5 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 282 | Reading & Writing - Pr.SAT 5 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 283 | Math - Pr.SAT 5 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 284 | Notes - Pr.SAT 5 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 285 | TEST DATE - Pr.SAT 6 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 286 | Composite Score - Pr.SAT 6 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 287 | Composite Percentile - Pr.SAT 6 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 288 | Reading & Writing - Pr.SAT 6 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 289 | Math - Pr.SAT 6 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 290 | Notes - Pr.SAT 6 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 291 | TEST DATE - Ac.SAT 1 | Date | 7 | 5 | 9 | `3-11-2023` | Date |
| 292 | Composite Score - Ac.SAT 1 | Number | 2404 | 7 | 4 | `0` | Numbers |
| 293 | Composite Percentile - Ac.SAT 1 | Text | 6 | 6 | 18 | — | Text |
| 294 | Reading & Writing - Ac.SAT 1 | Number | 2404 | 8 | 3 | `0` | Numbers |
| 295 | Math - Ac.SAT 1 | Number | 2404 | 7 | 3 | `0` | Numbers |
| 296 | Notes - Ac.SAT 1 | Text | 2 | 2 | 133 | — | Text |
| 297 | TEST DATE - Ac.SAT 2 | Date | 2 | 2 | 9 | `3-24-2023` | Date |
| 298 | Composite Score - Ac.SAT 2 | Number | 2404 | 3 | 4 | `0` | Numbers |
| 299 | Composite Percentile - Ac.SAT 2 | Text | 1 | 1 | 4 | — | Text |
| 300 | Reading & Writing - Ac.SAT 2 | Number | 2404 | 3 | 3 | `0` | Numbers |
| 301 | Math - Ac.SAT 2 | Number | 2404 | 3 | 3 | `0` | Numbers |
| 302 | Notes - Ac.SAT 2 | Text | 1 | 1 | 133 | — | Text |
| 303 | TEST DATE - Ac.SAT 3 | Date | 1 | 1 | 9 | `3-24-2023` | Date |
| 304 | Composite Score - Ac.SAT 3 | Number | 2404 | 2 | 4 | `0` | Numbers |
| 305 | Composite Percentile - Ac.SAT 3 | Text | 1 | 1 | 4 | — | Text |
| 306 | Reading & Writing - Ac.SAT 3 | Number | 2404 | 2 | 3 | `0` | Numbers |
| 307 | Math - Ac.SAT 3 | Number | 2404 | 2 | 3 | `0` | Numbers |
| 308 | Notes - Ac.SAT 3 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 309 | TEST DATE - Pr.ACT 1 | Date | 3 | 3 | 9 | `4-20-2024` | Date |
| 310 | Composite Score - Pr.ACT 1 | Number | 2404 | 4 | 2 | `0` | Numbers |
| 311 | Composite Percentile - Pr.ACT 1 | Text | 3 | 3 | 4 | — | Text |
| 312 | English - Pr.ACT 1 | Number | 2404 | 3 | 2 | `0` | Numbers |
| 313 | Math - Pr.ACT 1 | Number | 2404 | 4 | 2 | `0` | Numbers |
| 314 | Reading - Pr.ACT 1 | Number | 2404 | 4 | 2 | `0` | Numbers |
| 315 | Science - Pr.ACT 1 | Number | 2404 | 4 | 2 | `0` | Numbers |
| 316 | Essay - Pr.ACT 1 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 317 | Notes - Pr.ACT 1 | Text | 1 | 1 | 20 | — | Text |
| 318 | TEST DATE - Pr.ACT 2 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 319 | Composite Score - Pr.ACT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 320 | Composite Percentile - Pr.ACT 2 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 321 | English - Pr.ACT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 322 | Math - Pr.ACT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 323 | Reading - Pr.ACT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 324 | Science - Pr.ACT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 325 | Essay - Pr.ACT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 326 | Notes - Pr.ACT 2 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 327 | TEST DATE - Pr.ACT 3 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 328 | Composite Score - Pr.ACT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 329 | Composite Percentile - Pr.ACT 3 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 330 | English - Pr.ACT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 331 | Math - Pr.ACT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 332 | Reading - Pr.ACT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 333 | Science - Pr.ACT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 334 | Essay - Pr.ACT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 335 | Notes - Pr.ACT 3 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 336 | TEST DATE - Pr.ACT 4 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 337 | Composite Score - Pr.ACT 4 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 338 | Composite Percentile - Pr.ACT 4 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 339 | English - Pr.ACT 4 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 340 | Math - Pr.ACT 4 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 341 | Reading - Pr.ACT 4 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 342 | Science - Pr.ACT 4 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 343 | Essay - Pr.ACT 4 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 344 | Notes - Pr.ACT 4 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 345 | TEST DATE - Pr.ACT 5 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 346 | Composite Score - Pr.ACT 5 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 347 | Composite Percentile - Pr.ACT 5 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 348 | English - Pr.ACT 5 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 349 | Math - Pr.ACT 5 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 350 | Reading - Pr.ACT 5 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 351 | Science - Pr.ACT 5 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 352 | Essay - Pr.ACT 5 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 353 | Notes - Pr.ACT 5 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 354 | TEST DATE - Pr.ACT 6 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 355 | Composite Score - Pr.ACT 6 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 356 | Composite Percentile - Pr.ACT 6 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 357 | English - Pr.ACT 6 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 358 | Math - Pr.ACT 6 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 359 | Reading - Pr.ACT 6 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 360 | Science - Pr.ACT 6 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 361 | Essay - Pr.ACT 6 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 362 | Notes - Pr.ACT 6 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 363 | TEST DATE -Ac.ACT 1 | Date | 4 | 2 | 10 | `4-15-2023` | Date |
| 364 | Composite Score - Ac.ACT 1 | Number | 2404 | 5 | 2 | `0` | Numbers |
| 365 | Composite Percentile - Ac.ACT 1 | Number | 2 | 2 | 4 | `91.0` | Numbers |
| 366 | English - Ac.ACT 1 | Number | 2404 | 4 | 2 | `0` | Numbers |
| 367 | Math - Ac.ACT 1 | Number | 2404 | 5 | 2 | `0` | Numbers |
| 368 | Reading - Ac.ACT 1 | Number | 2404 | 5 | 2 | `0` | Numbers |
| 369 | Science - Ac.ACT 1 | Number | 2404 | 5 | 2 | `0` | Numbers |
| 370 | Essay - Ac.ACT 1 | Number | 2404 | 3 | 1 | `0` | Numbers |
| 371 | Notes - Ac.ACT 1 | Text | 3 | 3 | 133 | — | Text |
| 372 | TEST DATE - Ac.ACT 2 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 373 | Composite Score - Ac.ACT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 374 | Composite Percentile - Ac.ACT 2 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 375 | English - Ac.ACT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 376 | Math - Ac.ACT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 377 | Reading - Ac.ACT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 378 | Science - Ac.ACT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 379 | Essay - Ac.ACT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 380 | Notes - Ac.ACT 2 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 381 | TEST DATE - Ac.ACT 3 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 382 | Composite Score - Ac.ACT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 383 | Composite Percentile - Ac.ACT 3 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 384 | English - Ac.ACT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 385 | Math - Ac.ACT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 386 | Reading - Ac.ACT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 387 | Science - Ac.ACT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 388 | Essay - Ac.ACT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 389 | Notes - Ac.ACT 3 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 390 | Test Date - Pr.PSAT 1 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 391 | Composite Score - Pr.PSAT 1 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 392 | Composite Percentile - Pr.PSAT 1 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 393 | Reading & Writing - Pr.PSAT 1 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 394 | Math - Pr.PSAT 1 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 395 | Notes - Pr.PSAT 1 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 396 | Test Date - Pr.PSAT 2 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 397 | Composite Score - Pr.PSAT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 398 | Composite Percentile - Pr.PSAT 2 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 399 | Reading & Writing - Pr.PSAT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 400 | Math - Pr.PSAT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 401 | Notes - Pr.PSAT 2 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 402 | Test Date - Pr.PSAT 3 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 403 | Composite Score - Pr.PSAT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 404 | Composite Percentile - Pr.PSAT 3 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 405 | Reading & Writing - Pr.PSAT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 406 | Math - Pr.PSAT 3 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 407 | Notes - Pr.PSAT 3 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 408 | Test Date - Ac.PSAT 1 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 409 | Composite Score - Ac.PSAT 1 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 410 | Composite Percentile - Ac.PSAT 1 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 411 | Reading & Writing - Ac.PSAT 1 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 412 | Math - Ac.PSAT 1 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 413 | Notes - Ac.PSAT 1 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 414 | Test Date - Ac.PSAT 2 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 415 | Composite Score - Ac.PSAT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 416 | Composite Percentile - Ac.PSAT 2 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 417 | Reading & Writing - Ac.PSAT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 418 | Math - Ac.PSAT 2 | Number | 2404 | 1 | 1 | `0` | Numbers |
| 419 | Notes - Ac.PSAT 2 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 420 | Graduation Year (Please select June 1) | Date | 1034 | 17 | 9 | `6-1-2023` | Date |
| 421 | Year Starting College (Please select August 31) | Date | 21 | 7 | 9 | `8-31-2026` | Date |
| 422 | College Offer Accepted | Text | 23 | 19 | 56 | — | Text |
| 423 | Major or Field of Study | Text | 17 | 14 | 153 | — | Text |
| 424 | Enrolled in TC College Planning | Text | 1 | 1 | 16 | — | Text |
| 425 | Imported College Bound Notes | Long text | 22 | 20 | 363 | — | Long text |
| 426 | College Application 1 | Text | 6 | 6 | 19 | — | Text |
| 427 | College Application 2 | Text | 5 | 5 | 21 | — | Text |
| 428 | College Application 3 | Text | 4 | 4 | 29 | — | Text |
| 429 | College Application 4 | Text | 4 | 4 | 32 | — | Text |
| 430 | College Application 5 | Text | 4 | 4 | 22 | — | Text |
| 431 | College Application 6 | Text | 1 | 1 | 24 | — | Text |
| 432 | College Application 7 | Text | 1 | 1 | 32 | — | Text |
| 433 | College Application 8 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 434 | College Application 9 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 435 | College Application 10 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 436 | Application Notes 1 | Text | 1 | 1 | 12 | — | Text |
| 437 | Application Notes 2 | Text | 2 | 2 | 46 | — | Text |
| 438 | Application Notes 3 | Text | 1 | 1 | 12 | — | Text |
| 439 | Application Notes 4 | Text | 1 | 1 | 8 | — | Text |
| 440 | Application Notes 5 | Text | 1 | 1 | 19 | — | Text |
| 441 | Application Notes 6 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 442 | Application Notes 7 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 443 | Application Notes 8 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 444 | Application Notes 9 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 445 | Application Notes 10 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 446 | College 1 | Text | 4 | 4 | 19 | — | Text |
| 447 | College 2 | Text | 2 | 2 | 21 | — | Text |
| 448 | College 3 | Text | 1 | 1 | 23 | — | Text |
| 449 | College 4 | Text | 1 | 1 | 32 | — | Text |
| 450 | College 5 | Text | 1 | 1 | 13 | — | Text |
| 451 | Scholarship 1 | Text | 1 | 1 | 7 | — | Text |
| 452 | Scholarship 2 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 453 | Scholarship 3 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 454 | Scholarship 4 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 455 | Scholarship 5 | Empty | 0 | 0 | 0 | — | — (skip or create empty) |
| 456 | Value 1 | Currency | 2404 | 2 | 10 | `$0.00` | Numbers (unit `$`) |
| 457 | Value 2 | Currency | 2404 | 1 | 5 | `$0.00` | Numbers (unit `$`) |
| 458 | Value 3 | Currency | 2404 | 1 | 5 | `$0.00` | Numbers (unit `$`) |
| 459 | Value 4 | Currency | 2404 | 1 | 5 | `$0.00` | Numbers (unit `$`) |
| 460 | Value 5 | Currency | 2404 | 1 | 5 | `$0.00` | Numbers (unit `$`) |
