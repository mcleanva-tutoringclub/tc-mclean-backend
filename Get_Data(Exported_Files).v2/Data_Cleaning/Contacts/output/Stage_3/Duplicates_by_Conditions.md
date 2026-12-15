# Contacts – Stage 3: Duplicates by Conditions

- Input file: `Stage_2/Merged_Notes.csv`
- Rows checked: **2474**
- Output file: `Duplicates_by_Conditions.csv`

## Filter: First Name + Last Name + First Name (2) + Last Name (2)

- Duplicate groups: **2**
- Duplicate rows: **4**

| Group | Contact ID | Unique ID | First Name | Last Name | Email | SMS Number |
|---|---|---|---|---|---|---|
| 1 | 10 | 8V29000 | Candice | Haney | candice.cloos@gmail.com | +17038506155 |
| 1 | 6144 | 8WNF000 | Candice | Haney | candice.cloos@gmail.com | +17038506155 |
| 2 | 472 | 8UXF000 | Laura | Miller | lauraschinkmiller@verizon.net | +17038013687 |
| 2 | 5723 | 8X00000 | Laura | Miller | lmckennamiller@gmail.com | +17034477781 |

## Filter: Email + Email (2)

- Duplicate groups: **0**
- Duplicate rows: **0**

## Filter: SMS Number + SMS Number (2)

- Duplicate groups: **0**
- Duplicate rows: **0**

**Total rows flagged across all blocks: 4**