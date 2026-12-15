# Contacts – Stage 4: Cleaned Data

- Mode: **FLAG ONLY – data not changed** (`REMOVE_PLACEHOLDERS = False` in `clean_data.py`)
- Input file: `Stage_2/Merged_Notes.csv`
- Rows x Columns: **2474 x 152** (unchanged)
- Placeholders flagged: **113**
- Cells with placeholders: **110** (placeholder only: 94, placeholder + real data: 16)
- Output file: `Cleaned_Data.csv`
- Full cell list: `Flagged_Placeholders.csv` (original value + value after removal)
- Safety check (only placeholder text would be removed): **all OK**

## Flagged placeholders

| Placeholder | Flagged |
|---|---|
| `[add2]` | 82 |
| `[zip]` | 14 |
| `[lastname2]` | 8 |
| `[add1]` | 3 |
| `[firstname2]` | 3 |
| `[sms2]` | 3 |

## By column

| Column | Cells | Placeholder Only | Placeholder + Data |
|---|---|---|---|
| Address 2 | 49 | 49 | 0 |
| Address 2 (2) | 29 | 29 | 0 |
| Last Name (2) | 8 | 7 | 1 |
| Zip Code | 6 | 2 | 4 |
| Zip Code (2) | 5 | 1 | 4 |
| SYS \| Unformatted Prefill Link | 4 | 0 | 4 |
| First Name (2) | 3 | 2 | 1 |
| SMS Number (2) | 3 | 3 | 0 |
| Address | 2 | 1 | 1 |
| Address (2) | 1 | 0 | 1 |

## Cells with placeholder + real data (real data is always kept)

| Contact ID | Unique ID | Column | Original Value | Value After Removal | Check |
|---|---|---|---|---|---|
| 2409 | 8T9E000 | Address | `[add1]1732 N Culpeper St` | `1732 N Culpeper St` | OK |
| 2409 | 8T9E000 | Zip Code | `[zip]22207` | `22207` | OK |
| 114 | 8V21000 | Zip Code | `[zip]22046` | `22046` | OK |
| 5253 | 8XJI000 | Zip Code | `22101[zip]` | `22101` | OK |
| 5463 | 8X7G000 | Zip Code | `[zip]22066` | `22066` | OK |
| 5989 | 8WTQ000 | First Name (2) | `[firstname2]Rob` | `Rob` | OK |
| 5954 | 8WSP000 | Last Name (2) | `[lastname2]Lindeman` | `Lindeman` | OK |
| 2409 | 8T9E000 | Address (2) | `[add1]1732 N Culpeper St` | `1732 N Culpeper St` | OK |
| 2409 | 8T9E000 | Zip Code (2) | `[zip]22207` | `22207` | OK |
| 5104 | 8XQ3000 | Zip Code (2) | `[zip]22101` | `22101` | OK |
| 114 | 8V21000 | Zip Code (2) | `[zip]22046` | `22046` | OK |
| 5253 | 8XJI000 | Zip Code (2) | `22101[zip]` | `22101` | OK |
| 5257 | 8XJ6000 | SYS \| Unformatted Prefill Link | `https://tutoringclub.pages.ontraport.net/family-information-emergency-release/?uniqueid=8XJ6000&firstname=Christina&last…` | `https://tutoringclub.pages.ontraport.net/family-information-emergency-release/?uniqueid=8XJ6000&firstname=Christina&last…` | OK |
| 249 | 8V5E000 | SYS \| Unformatted Prefill Link | `https://tutoringclub.pages.ontraport.net/family-information-emergency-release/?uniqueid=8V5E000&firstname=Melinda&lastna…` | `https://tutoringclub.pages.ontraport.net/family-information-emergency-release/?uniqueid=8V5E000&firstname=Melinda&lastna…` | OK |
| 114 | 8V21000 | SYS \| Unformatted Prefill Link | `https://tutoringclub.pages.ontraport.net/family-information-emergency-release/?uniqueid=8V21000&firstname=Dana&lastname=…` | `https://tutoringclub.pages.ontraport.net/family-information-emergency-release/?uniqueid=8V21000&firstname=Dana&lastname=…` | OK |
| 5253 | 8XJI000 | SYS \| Unformatted Prefill Link | `https://tutoringclub.pages.ontraport.net/family-information-emergency-release/?uniqueid=8XJI000&firstname=Lindsay&lastna…` | `https://tutoringclub.pages.ontraport.net/family-information-emergency-release/?uniqueid=8XJI000&firstname=Lindsay&lastna…` | OK |

## Other [tags] found – not touched, please review

None.
