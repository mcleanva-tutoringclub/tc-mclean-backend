# Pipeline – Stage 4: Cleaned Data

- Mode: **FLAG ONLY – data not changed** (`REMOVE_PLACEHOLDERS = False` in `clean_data.py`)
- Input file: `Stage_2/Merged_Notes.csv`
- Rows x Columns: **1550 x 132** (unchanged)
- Placeholders flagged: **126**
- Cells with placeholders: **126** (placeholder only: 113, placeholder + real data: 13)
- Output file: `Cleaned_Data.csv`
- Full cell list: `Flagged_Placeholders.csv` (original value + value after removal)
- Safety check (only placeholder text would be removed): **all OK**

## Flagged placeholders

| Placeholder | Flagged |
|---|---|
| `[add2]` | 95 |
| `[zip]` | 12 |
| `[lastname2]` | 10 |
| `[add1]` | 3 |
| `[firstname2]` | 3 |
| `[sms2]` | 3 |

## By column

| Column | Cells | Placeholder Only | Placeholder + Data |
|---|---|---|---|
| Primary Contact Address 2 | 62 | 62 | 0 |
| Secondary Contact Address 2 | 33 | 33 | 0 |
| Secondary Contact Last Name | 10 | 9 | 1 |
| Primary Contact Zip Code | 7 | 2 | 5 |
| Secondary Contact Zip | 5 | 1 | 4 |
| Secondary Contact First Name | 3 | 2 | 1 |
| Secondary Contact SMS Number | 3 | 3 | 0 |
| Primary Contact Address | 2 | 1 | 1 |
| Secondary Contact Address | 1 | 0 | 1 |

## Cells with placeholder + real data (real data is always kept)

| ID | Unique ID | Column | Original Value | Value After Removal | Check |
|---|---|---|---|---|---|
| 612 | 5KMS7PU | Primary Contact Address | `[add1]1732 N Culpeper St` | `1732 N Culpeper St` | OK |
| 884 | 5KF87PU | Primary Contact Zip Code | `22101[zip]` | `22101` | OK |
| 660 | 5KJO7PU | Primary Contact Zip Code | `[zip]22046` | `22046` | OK |
| 1108 | 5JES7PU | Primary Contact Zip Code | `[zip]22066` | `22066` | OK |
| 612 | 5KMS7PU | Primary Contact Zip Code | `[zip]22207` | `22207` | OK |
| 1527 | 5J537PU | Primary Contact Zip Code | `[zip]22066` | `22066` | OK |
| 1696 | 5JSG7PU | Secondary Contact First Name | `[firstname2]Rob` | `Rob` | OK |
| 1656 | 5JU07PU | Secondary Contact Last Name | `[lastname2]Lindeman` | `Lindeman` | OK |
| 612 | 5KMS7PU | Secondary Contact Address | `[add1]1732 N Culpeper St` | `1732 N Culpeper St` | OK |
| 884 | 5KF87PU | Secondary Contact Zip | `22101[zip]` | `22101` | OK |
| 855 | 5KEF7PU | Secondary Contact Zip | `[zip]22101` | `22101` | OK |
| 660 | 5KJO7PU | Secondary Contact Zip | `[zip]22046` | `22046` | OK |
| 612 | 5KMS7PU | Secondary Contact Zip | `[zip]22207` | `22207` | OK |

## Other [tags] found – not touched, please review

None.
