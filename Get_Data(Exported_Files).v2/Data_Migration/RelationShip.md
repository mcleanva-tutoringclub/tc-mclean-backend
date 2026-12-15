# Data Migration – Memory: How Contacts, Students and Pipelines Relate

> Analysed on **2026-11-24** from the Stage 4 output of each folder
> (`<Folder>/output/Stage_4/Cleaned_Data.csv`), after running all 3 pipelines
> (Stages 1–4). Counts will change when the data is re-exported; the
> *structure* of the relationships will not.

---

## 1. The three datasets

| Dataset | Final file | Rows x Cols | Record key | What one row is |
|---|---|---|---|---|
| **Contacts** | `Contacts/output/Stage_4/Cleaned_Data.csv` | 2474 x 152 | `Contact ID` (also `Unique ID`) | A **family / household**: up to 4 guardians in one row (`First Name`, `First Name (2)`, `(3)`, `(4)`, …) |
| **Students** | `Students/output/Stage_4/Cleaned_Data.csv` | 2404 x 460 | `ID` (also `Unique ID`) | One **student** (child) |
| **Pipelines** | `Pipeline/output/Stage_4/Cleaned_Data.csv` | 1550 x 132 | `ID` (also `Unique ID`) | One **sales opportunity / lead** for a family |

All keys are unique and never blank in the final files. `ID` / `Contact ID`
are numeric Ontraport IDs; `Unique ID` is Ontraport's 7-char code (e.g. `8T9E000`).

---

## 2. Relationship diagram

```
                    ┌──────────────────────────┐
                    │        CONTACTS          │
                    │  key: Contact ID         │
                    │  (family: guardians 1-4) │
                    └───────▲──────────▲───────┘
            Primary Contact │          │ Primary Contact
            (lookup, N : 1) │          │ (lookup, N : 1)
                            │          │
        ┌───────────────────┴──┐    ┌──┴───────────────────┐
        │       STUDENTS       │    │      PIPELINES       │
        │  key: ID             │    │  key: ID             │
        │  (one child)         │    │  (one opportunity)   │
        └──────────────────────┘    └──────────────────────┘
                 ▲                              │
                 └ - - - - - - - - - - - - - - -┘
          NO direct link. Indirect only: same Primary Contact
          (+ optional name match on "Web Inquiry - Student Name")
```

- **Contacts is the parent table.** Students and Pipelines both point *up* to a contact.
- **Students ↔ Pipelines have no ID link to each other.**

---

## 3. The link field: `Primary Contact`

The **only** lookup column in all three datasets. It exists in **Students** and **Pipelines**
(filled on every row) and points to **Contacts.`Contact ID`**.

Format:
```
<Contact ID>: <First Last> (<email>) - Added <unix timestamp>
6158: Karim Fadel (kfadel@gmail.com) - Added 1792454594
```

Parse with:
```python
r"^\s*(?P<id>\d+)\s*:\s*(?P<name>.*?)\s*(?:\((?P<email>[^()]*)\))?\s*-\s*Added\s*(?P<added>\d+)\s*$"
```
- `id` → join to `Contacts["Contact ID"]`. **This is the key to use.**
- `email` → always equals the contact's `Email` (checked: 100 % match).
- `added` → Unix timestamp of when the contact was added
  (`1792454594` = 2026-10-20 00:03 UTC). Not needed for linking.
- Empty link = `0:   () - Added 0` → **no primary contact set** (see §6).

---

## 4. Each relationship, both directions

### 4.1 Contacts → Students (one contact has 0..many students)

- **1801 of 2474 contacts** (73 %) have at least one student.
- Students per contact: **1** → 1292 · **2** → 446 · **3** → 57 · **4** → 5 · **7** → 1.
- `Contacts."Current Students Counter"` = number of that contact's students with
  `Student Status = "Current Student"` (matches for 2457 / 2474 contacts).
  It is **not** the total number of students.
- `Contacts."Student Full Name"` is almost empty (32 rows) – **don't use it to link**.

### 4.2 Students → Contacts (each student has exactly 1 primary contact)

- Link: `Students."Primary Contact"` → id → `Contacts."Contact ID"`.
- **2382 of 2404** students link to an existing contact.
- **22** students have the empty link `0:` (no contact): status
  Lost 15 · Graduate 3 · Past Student 2 · Lead 2.
- The student row also **copies** the guardians' details (these are copies, not links):
  - `Primary Contact First Name / Last Name / Email / SMS Number / …` = the contact's
    guardian 1 (`Primary Contact Email` = `Contacts.Email`: 100 % match).
  - `Secondary Contact First Name / Last Name / Email / …` = the contact's guardian 2
    (`Secondary Contact Email` = `Contacts."Email (2)"`: 1338 / 1338 match).
  → In the target system these should come **from the linked contact**, not be
  re-entered per student.

### 4.3 Contacts → Pipelines (one contact has 0..many pipelines)

- **1469 of 2474 contacts** (59 %) have at least one pipeline.
- Pipelines per contact: **1** → 1417 · **2** → 48 · **3** → 4.

### 4.4 Pipelines → Contacts (each pipeline has exactly 1 primary contact)

- Link: `Pipelines."Primary Contact"` → id → `Contacts."Contact ID"`.
- **1525 of 1550** pipelines link to an existing contact.
- **25** pipelines have the empty link `0:` (no contact): stage
  Lead call (Booked In) 23 · Did not proceed 1 · blank stage 1.
- Same copied guardian fields as Students: `Primary Contact *` = guardian 1
  (100 % match), `Secondary Contact *` = guardian 2 (`Secondary Contact Email` =
  `Contacts."Email (2)"`: 533 / 533 match).

### 4.5 Pipelines → Students (indirect, through the shared contact)

There is **no Student ID on a pipeline**. A pipeline is for a *family*, not a
specific student. The only connections:

1. **Same Primary Contact** – 1017 of 1550 pipelines (66 %) belong to a contact
   that also has students.
2. **`Web Inquiry - Student Name`** (free text typed in the web form), compared with
   the names of the same contact's students:

   | Result | Pipelines |
   |---|---|
   | Field empty | 799 |
   | Contact has no students | 358 |
   | Full name matches a student | 226 |
   | Only first name matches | 110 |
   | No match | 57 |

   So a pipeline can be tied to a specific student for at most **~336** pipelines
   (226 confident + 110 likely); the rest can only be tied at family level.

### 4.6 Students → Pipelines (indirect, through the shared contact)

- **1274 of 2404 students** (53 %) have a contact who also has a pipeline.
- No field on the student record points to a pipeline.
- A contact can have several students and several pipelines, so without a name
  match it is **many-to-many at family level** – you can't say which pipeline
  belongs to which child.

### 4.7 Coverage summary (per contact)

| Contact has… | Contacts |
|---|---|
| Students **and** pipelines | 937 |
| Only students | 864 |
| Only pipelines | 532 |
| Neither (contact only) | 141 |
| **Total** | **2474** |

---

## 5. Status fields (useful for mapping)

- **Students `Student Status`:** Past Student 942 · Lost 838 · Lead 254 · Graduate 185 ·
  Current Student 101 · Gameplan 77 · Trial or Assessment 7
- **Pipelines `Pipeline Stage`:** Did not proceed 379 · Inbound lead (Not booked) 370 ·
  Enrolled 355 · Lead call (Booked In) 106 · Inquiry Qualified 75 · Gameplan meeting 68 ·
  Assessment 64 · Trial hour 29
- **Pipelines `Pipeline Status`:** Pending 665 · Closed - Lost 388 · Closed - Won 332 · Done 130
- **Pipelines `Lead Stage`:** New 551 · Cold 288 · Hot 161 · Warm 99 · Cool 26
- **Pipelines `Lead Status`:** Engaged 875 · Silent 214 · Dead 19 · Unreachable 17

---

## 6. Edge cases to handle in the migration scripts

| Case | Count | Note |
|---|---|---|
| Student with no contact (`0:   () - Added 0`) | 22 | Decide: skip, create placeholder contact, or migrate unlinked |
| Pipeline with no contact (`0:   () - Added 0`) | 25 | Mostly "Lead call (Booked In)" |
| Contact with no students and no pipelines | 141 | Contact-only records |
| Stage 3 duplicates – flagged, not merged | Contacts 4 rows · Pipelines 96 rows | Decide before migration |
| Placeholders – flagged, not removed | Contacts 110 · Pipelines 126 · Students 98 cells | `REMOVE_PLACEHOLDERS` in each `clean_data.py` |
| Notes – several notes per row | All 3 datasets | 5 note columns, entries joined by a divider; split back into single notes if the target needs one note per record |
| Contacts guardians 3 & 4 | `First Name (3)`: 10 · `(4)`: 1 | Rare; Students/Pipelines only copy guardians 1–2 |

---

## 7. Migration order (because of the links)

1. **Contacts** first – keep a map `old Contact ID → new target contact ID`.
2. **Students** – resolve `Primary Contact` id through that map.
3. **Pipelines** – resolve `Primary Contact` id through that map.
4. Optional: tie pipelines to students where `Web Inquiry - Student Name`
   matches a student of the same contact (§4.5).

---

## 8. Still open

- Target system and its field mapping – not decided yet.
- Rules for the edge cases in §6.
