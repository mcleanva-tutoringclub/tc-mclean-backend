# monday.com API – Migration Reference

> Research for migrating the cleaned Ontraport data (Contacts, Students,
> Pipelines) into monday.com boards through the monday GraphQL API.
> Collected on **2026-11-24** from the official docs at developer.monday.com.
> Current API version on that date: **`2026-10`** (see §1). monday changes
> limits and fields between versions, so re-check a page before relying on an
> exact number. **"Not stated"** means the docs page did not say.

---

## 1. Connecting to the API

| Item | Value |
|---|---|
| Endpoint | `POST https://api.monday.com/v2` |
| File upload endpoint | `POST https://api.monday.com/v2/file` (multipart/form-data, up to 500 MB) |
| Auth header | `Authorization: <personal API token>` (raw token; the docs example shows no `Bearer`) |
| Content type | `Content-Type: application/json` |
| Version header | `API-Version: 2026-10` |
| Where to get the token | monday → profile picture → Developers → API token → Show |

**API versions (as of 2026-11-24)**

| Version | Status |
|---|---|
| `2026-07` | Maintenance |
| `2026-10` | **Current (default)**, from Oct 26, 2026 until Jan 15, 2027 |
| `2027-01` | Release candidate, unstable; becomes Current on Jan 15, 2027 |

How the version header behaves:

- **No header:** Current is used.
- **Unknown version name:** falls back to Current.
- **Malformed name** such as `2023`: `InvalidVersionException`.
- **Pin a version** in the migration scripts so results don't change mid-project.
- **Bulk import** (§9) needs `2026-07` or later.

---

## 2. Object model (how a board is built)

```
Workspace
 └── Folder (optional)
      └── Board  ──────────── columns (id, title, type, settings)
           ├── Group  (sections inside a board)
           │    └── Item  (one row; has item_name + column values)
           │         ├── Subitems (live on a separate "subitems board")
           │         └── Updates  (comments / notes on the item)
           └── Connect-boards column ──► items on another board (relations)
```

For this project, the expected mapping (to be confirmed in `MondayStructure.md`) is:

| Ontraport dataset | monday board |
|---|---|
| Contacts (families) | `Family_Database` board |
| Students | `Student_Database` board |
| Pipelines | `Leads_Pipeline` board |
| Ontraport notes | Updates on each item (§8) |
| `Primary Contact` link | Connect-boards column from the Student and Leads boards to the Family board (§6.15) |

---

## 3. Boards

### `create_board`

Rate limit: **40 per minute**.

```graphql
mutation {
  create_board(board_name: "my board", board_kind: public, item_nickname: { preset_type: "item" }) { id }
}
```

Arguments:

- **Required:** `board_name: String!` and `board_kind: BoardKind!` (`private` | `public` | `share`).
- **Placement:** `workspace_id`, `folder_id`.
- **Content:** `template_id`, `description`, and `empty: Boolean`. With `empty: true` there are no default items.
- **People:** `board_owner_ids`, `board_owner_team_ids`, `board_subscriber_ids`, `board_subscriber_teams_ids`.

### Reading boards

```graphql
query { boards(ids: [1234567890]) { id name columns { id title type settings } groups { id title } } }
```

Arguments:

- **Selection:** `ids`, `workspace_ids`, `board_kind`, `state` (default `active`).
- **Paging:** `limit` (default 25), `page` (starts at 1).
- **Order:** `order_by` (`created_at` | `used_at`).

### `duplicate_board`

Also **40 per minute**. Arguments:

- `board_id`
- `duplicate_type`: `duplicate_board_with_structure` | `duplicate_board_with_pulses` | `duplicate_board_with_pulses_and_updates`
- `board_name`, `workspace_id`, `folder_id`, `keep_subscribers`

It runs asynchronously, so the first response may be partial.

- **Items per board limit:** 10,000 items (`ItemsLimitationException`). Our largest dataset is about 2,474 rows, which is within the limit.

---

## 4. Groups

```graphql
mutation {
  create_group(board_id: 1234567890, group_name: "new group", group_color: "#ff642e",
               relative_to: "test_group", position_relative_method: before_at) { id }
}
```

- **Arguments:** `board_id: ID!`, `group_name: String!` (max 255 chars), `group_color` (HEX including `#`), `relative_to`, `position_relative_method` (`before_at` | `after_at`).
- **Read:** `boards(ids: X) { groups { id title } }`.
- **Other mutations:** `duplicate_group` (40/min), `archive_group`, `delete_group`, `move_item_to_group(item_id, group_id)`.
- **Possible use:** one group per status, e.g. Students by `Student Status`, or Leads by `Pipeline Stage`.

---

## 5. Columns

### Reading a board's columns

Use this to get column IDs, types and label settings:

```graphql
query { boards(ids: [1234567890]) { columns { id title type settings } } }
```

**Write column values using the column `id`, not the title.**

### `create_column`

```graphql
mutation {
  create_column(board_id: 1234567890, title: "Work Status", column_type: status,
                description: "This is my work status column") { id title }
}
```

- **Arguments:** `board_id: ID!`, `title: String!`, `column_type: ColumnType!`, plus optional `description`, `defaults` (JSON, validated against `get_column_type_schema`), `id`, `after_column_id`.
- **Custom column `id` rules:**
  - 1–20 characters.
  - Lowercase a–z and `_` only.
  - Unique on the board, and can't be reused even after the column is deleted.
  - A column id like `ontraport_id` or `contact_id` makes the scripts readable.
- **Other column mutations:**
  - `change_column_title(board_id, column_id, title)`
  - `change_column_metadata(board_id, column_id, column_property: title|description, value)`
  - `update_column(... revision: String! ...)`, where `revision` is required for optimistic locking
  - `delete_column(board_id, column_id)`
- **Settings schema for any type:** `get_column_type_schema`. Use the typed `settings` field; `settings_str` is deprecated from 2025-10.
- **Columns per board limit:** not stated.

---

## 6. Column value formats (the important part)

There are **3 ways to write** a value.

| Mutation | Value format | Use when |
|---|---|---|
| `change_simple_column_value(board_id, item_id, column_id, value: String)` | Plain string, e.g. `"Done"` | Quick single-column updates (not every type supports it) |
| `change_column_value(board_id, item_id, column_id, value: JSON!)` | JSON object | One column, full format |
| `change_multiple_column_values(board_id, item_id, column_values: JSON!)` | JSON object of `{column_id: value}` | **Recommended:** several columns in 1 call. It's required for connect-boards columns, and simple and JSON values can be mixed |
| `create_item(..., column_values: JSON)` | Same JSON as above | Set values while creating the item |

`column_values` is passed as a **JSON string**, so the inner quotes are escaped:
`column_values: "{\"status\":{\"label\":\"Done\"},\"date4\":{\"date\":\"2021-01-01\"}}"`.
In a script, build a Python dict and pass `json.dumps(dict)` as a GraphQL variable.

**Clearing a value:**

- In JSON: `{"<column_id>": null}`.
- With `change_simple_column_value`: `value: ""`. This doesn't work for Location, which returns an error.

### 6.1 Text — type `text`

- **JSON:** `{"text": "Sample text"}`
- **Simple:** `"Sample text"`
- **Limits:** about 64 KB per column value.

### 6.2 Long text — type `long_text`

- **JSON:** `{"long_text": {"text": "line 1\nline 2"}}`
- **Simple:** a plain string; newlines as `\n`.
- **Limit: 2,000 characters.** Longer notes won't fit, so put notes in Updates (§8).
- Rich text needs API version 2027-01 or later.

### 6.3 Numbers — type `numbers`

- **JSON:** `{"numbers": "42.5"}` (number as a **string**)
- **Simple:** `"42.5"`
- **Clear:** `null`. ⚠ An empty string `""` in JSON sets the value to **0**.
- **Create options:**
  - `defaults: {"unit":{"symbol":"$","direction":"left","precision":2}}`
  - `precision` takes -1 for automatic, or 0 to 5.

### 6.4 Date — type `date`

- **JSON:** `{"date": {"date": "2026-06-15"}}`, or with a time: `{"date": {"date": "2026-06-15", "time": "09:00:00"}}`
- **Simple:** `"2026-06-15"` or `"2026-06-15 09:00:00"`
- **Format:** `YYYY-MM-DD`; time is `HH:MM:SS` in **UTC**.
- ⚠ Ontraport dates look like `2-19-2021 01:38 PM (EST)`, so they must be converted: parse M-D-YYYY h:mm AM/PM in EST/EDT, then convert to UTC.

### 6.5 Phone — type `phone`

- **JSON:** `{"phone": {"phone": "+12025550169", "countryShortName": "US"}}`
- **Simple:** `"+12025550169 US"` (number, a space, then the uppercase ISO-2 country code)
- **Validation:** Google libphonenumber, for the given country. US numbers without `+1` (`2025550169`) are also accepted.
- ⚠ Invalid numbers are rejected. Normalise Ontraport phone values to E.164 first; they come in mixed forms like `+17032984945` and `%2B1…` inside links.

### 6.6 Email — type `email`

- **JSON:** `{"email": {"email": "a@b.com", "text": "a@b.com"}}`. **Both keys are required**; use the address as `text` if there's no display name.
- **Simple:** `"a@b.com a@b.com"` (email, a space, then display text; both are required)
- Filters match the **display text**, not the address.

### 6.7 Link — type `link`

- **JSON:** `{"link": {"url": "https://monday.com", "text": "Go to monday!"}}` (`text` is optional)
- **Simple:** `"https://monday.com Go to monday!"`. A URL with no display text returns an error in the simple form.
- The URL **must start with `http://` or `https://`**.
- Useful for the Ontraport prefill links, e.g. `SYS | Unformatted Prefill Link`.

### 6.8 Status — type `status`

- **JSON by label:** `{"status": {"label": "Done"}}`
- **JSON by id:** `{"status": {"index": 1}}`. ⚠ `index` is the label **id**, not its position.
- **Simple:** `"Done"` or `"1"`.
- **Limits:**
  - Max **40 labels** per column.
  - Label max **30 characters**.
  - Numeric labels such as `"2023"` must always be updated **by index**.
- **Missing labels:** a label that doesn't exist returns an error unless `create_labels_if_missing: true` is passed. That creates the label, but needs permission to change the board structure.
- **Good fit for:** `Student Status`, `Pipeline Stage`, `Pipeline Status`, `Lead Stage`, `Lead Status`. They have 7, 8, 4, 5 and 4 distinct values respectively, all well under 40. See `RelationShip.md` §5.

### 6.9 Dropdown — type `dropdown`

- **JSON:** `{"dropdown": {"labels": ["Marketing", "Engineering"]}}` or `{"dropdown": {"ids": [1, 2]}}`
- **Simple:** `"Marketing, Engineering"` or `"1,2"`. Don't mix labels and ids.
- **Clear:** `null` or `{"dropdown": {"labels": []}}`.
- Labels must exist, or use `create_labels_if_missing: true`.
- **Multi-select:** use dropdown for multi-select values, such as subjects or the comma-separated `Contact Tags`.

### 6.10 People — type `people`

- **JSON:** `{"people": {"personsAndTeams": [{"id": 48202303, "kind": "person"}]}}`, where `kind` is `person` | `team` and `id` is an integer monday **user id**.
- **Simple:** `"48202303,331"` (user ids).
- ⚠ Writing **replaces** everyone currently assigned.
- ⚠ Users must exist in monday. Ontraport `Owner`, `Student Success Coach` and similar fields need a name → monday user id map; otherwise store them as text.

### 6.11 Checkbox — type `checkbox`

- **JSON:** `{"checkbox": {"checked": "true"}}`
- **Uncheck / clear:** `{"checkbox": null}`.
- **No simple form.**
- **Bulk import values:**
  - Truthy: `true`, `yes`, `y`, `x`, `checked`, `1`
  - Falsy: `false`, `no`, `n`, `0`, `unchecked`
- **Good fit for:** Yes/No fields such as `Student Has Anxiety?` and `Checked Student's Grades?`.

### 6.12 Country — type `country`

- **JSON:** `{"country": {"countryCode": "US", "countryName": "United States"}}`. **Both** are required; ISO-2 code.
- **No simple form.**

### 6.13 Location — type `location`

- **JSON:** `{"location": {"lat": "40.7128", "lng": "-74.0060", "address": "New York, NY"}}`
- **Simple:** `"40.7128 -74.0060 New York, NY"`. Clearing with `""` is **not** supported.
- **Coordinates required:** lat/lng must be in range. Ontraport has no coordinates, so **store addresses in Text columns** unless you geocode them.

### 6.14 Timeline — type `timeline`

- **JSON:** `{"timeline": {"from": "2026-03-01", "to": "2026-03-15"}}`
- **No simple form.**

### 6.15 Connect boards (relations) — type `board_relation`

- **JSON:** `{"<column_id>": {"item_ids": [1122334455, 5544332211]}}`
- **Must use `change_multiple_column_values`** (or `create_item`). There is no simple form.
- **Clear:** `{"<column_id>": null}`.
- ⚠ The target board must **already be connected in the column's settings**. Create the column with:
  - `create_column(column_type: board_relation, defaults: {boardIds, allowMultipleItems, allowCreateReflectionColumn})`
- **Item ids:** they must be **monday item ids** on the connected board, not Ontraport ids. You need an `Ontraport Contact ID → monday item id` map (see §11).
- **Use `item_ids`,** not the old `linkedPulseIds`.
- **Reading values:** use `linked_item_ids` / `linked_items`. `text` and `value` return null for this type.
- **Bulk import limits:** up to 50 linked items per cell, and 5 board-relation columns per import.

### 6.16 Files — file column

- **Upload:**
  - `add_file_to_column(item_id: ID!, column_id: String!, file: File!)`, sent to `https://api.monday.com/v2/file` as multipart.
  - `add_file_to_update(update_id, file)` attaches a file to an update.
- **Allowed types:** JPEG, Word, PDF, XLSX, GIF, MP4, CSV, SVG, TXT, AI.
- **Not stated:** the exact multipart field layout. Check it before using.

### 6.17 Mirror — type `mirror` (values shown from a connected board)

**What it is:** a Mirror column shows values from items on another board,
**through a Connect-boards column**. Nothing is copied. For example, on the
Student board, a Mirror can show the linked family's phone and email from the
Family board.

**It depends on a Connect-boards column.** When creating the Mirror, you name the
connect-boards column that supplies the linked items, and which columns of the
linked board to show.

**What the API can do with it**

| Operation | Supported |
|---|---|
| Read | Yes |
| Create the column | Yes |
| Update / write values | **No** |
| Clear | **No** |
| Filter | **No** |

> "Mirror column values cannot be updated or cleared directly — they reflect the
> source column's value on the connected board."

**What this means for the migration:**

- **Don't send values to a Mirror column.** Instead:
  1. Fill the **source** column on the Family board.
  2. Set the **Connect-boards** link (`item_ids`, §6.15) on the Student and Lead items.
- The Mirror then shows the family's data automatically.
- This replaces the copied fields: `Primary Contact First Name / Email / SMS`, `Secondary Contact *`, and so on. As `RelationShip.md` §4.2 shows, those are duplicates of the family's guardians, so mirror them instead of re-entering them.

**Creating a Mirror column**

```graphql
mutation {
  create_column(
    board_id: 1234567890
    title: "Linked Status"
    column_type: mirror
    defaults: "{\"settings\": {\"relation_column\": {\"board_relation\": true}, \"displayed_linked_columns\": [{\"board_id\": \"9876543210\", \"column_ids\": [\"status\"]}]}}"
  ) { id title type settings }
}
```

`defaults.settings` fields:

- **`relation_column`:** `{"<connect boards column id>": true}`. This is the connect-boards column that supplies the linked items.
- **`displayed_linked_columns`:** `[{"board_id": "<linked board id>", "column_ids": ["<col id>", ...]}]`. These are the columns to show from the linked board.
- **`sumType`:** for status mirrors, `"doneOnly"` (done %) or `"allStatuses"` (count per status).
- **`calcType`:** for date mirrors, `"earliestToLatest"`, `"earliest"` or `"latest"`.

**Reading Mirror values**

`text` and `value` return **null** for this type. Use `display_value` or `mirrored_items` instead:

```graphql
query {
  items(ids: [1234567890]) {
    name
    column_values {
      ... on MirrorValue {
        id
        display_value          # all mirrored values as one comma-separated string
        mirrored_items {
          linked_item { id name }
          mirrored_value {
            ... on StatusValue { label index }
            ... on TextValue { text }
          }
        }
      }
    }
  }
}
```

- `MirroredItem` has these fields: `linked_board`, `linked_board_id`, `linked_item`, `mirrored_value`.
- `mirrored_value` is a union of the column value types, e.g. `StatusValue`, `TextValue`, `NumbersValue` or `DateValue`.

**Limits and unknowns**

- **Lookups:** a Mirror can't be used in `items_page_by_column_values`, so it can't be an upsert key.
- **Formulas:** a Formula can't reference a Mirror or a Connect-boards column.
- **Not stated in the API docs:**
  - which column types can be mirrored (the examples show status, text, numbers and date);
  - how many Mirror columns a board can have;
  - the complexity cost;
  - whether editing a mirrored value in the UI writes back to the source item.

  The help-center article on the Mirror column refused automated access (HTTP 403), so it wasn't read.
- **`allowCreateReflectionColumn`:** this option on the Connect-boards column is described inconsistently on the connect page. The defaults table says it creates a "mirror (two-way) column on the connected board"; the callout says it creates "a corresponding connect boards column on the target board". Check this in the UI.

### 6.18 Formula — type `formula`

- **Read-only.** "Formulas are computed server-side and cannot be written via the API."
- **API support:** Read Yes / Create Yes / Update **No** / Clear **No** / Filter **No**.
- **Create** with the generic `create_column` mutation, e.g. `column_type: formula` and `defaults: "{\"settings\":{\"formula\":\"{numbers_col} * {rate_col}\"}}"`.
- **For the migration:** never send values to it. Fill the columns it references instead.

---

## 7. Items and subitems

### `create_item`

```graphql
mutation {
  create_item(board_id: 1234567890, group_id: "group_one", item_name: "new item",
              column_values: "{\"date\":\"2023-05-25\"}", create_labels_if_missing: true) { id }
}
```

- **Required:** `board_id: ID!` and `item_name: String!`.
- **Item name length:** **1–255 characters** (`ItemNameTooLongException`).
- **Optional:** `group_id`, `column_values: JSON`, `create_labels_if_missing`, `relative_to`, `position_relative_method`.
- **Save the returned `id`.** It's the monday item id that other boards need for connect-boards links.

### Other item mutations

- `duplicate_item(board_id, item_id, with_updates)`
- `move_item_to_group(item_id, group_id)`
- `archive_item(item_id)`
- `delete_item(item_id)`

### Subitems

```graphql
mutation {
  create_subitem(parent_item_id: 1234567890, item_name: "New subitem",
                 column_values: "{\"date0\":\"2023-05-25\"}") { id board { id } }
}
```

- **Where they live:** subitems are on a **separate subitems board**. Read `board { id }` from the result to get its id. Its columns are configured on that board.
- **Subitem columns:** `subitem_columns` on Board is only available from API `2027-01`. Not stated how to read them on earlier versions.
- **Read:** `items(ids: X) { subitems { id name column_values { id text value } } }`.
- **Possible use:** test scores or college-planning entries under a student.

---

## 8. Updates (where Ontraport notes go)

```graphql
mutation { create_update(item_id: 9876543210, body: "Note text", original_creation_date: "2021-02-19") { id } }
```

- **Arguments:** `item_id`, `body: String!`, `parent_id` (for a reply), `mentions_list`, and `original_creation_date`.
  - `original_creation_date` is ISO: `YYYY-MM-DD` or `YYYY-MM-DDTHH:mm:ssZ`.
  - Future dates and dates **before 2012-01-01 are rejected**.
- **Body format:** read back as HTML. The input format is not stated; plain text works, and HTML is likely fine.
- **No author argument.** The update is posted by the token's user, so add the original author in the body text, e.g. `Katherine Carroll · Manual · 2-19-2021 01:38 PM (EST)`.
- **Our merged notes:** they keep the 5 note columns separate, with entries joined by a divider. To post **one update per note**:
  - Split each column on its divider: Contacts `--------------------`, Pipeline `-----------------------`, Students `\n---------------\n`.
  - Pair the entries by position: note *i* goes with author *i*, created date *i* and type *i*.
- **Attachments:** `add_file_to_update(update_id, file)`.

---

## 9. Bulk import (alternative to item-by-item)

Needs `API-Version: 2026-07` or later.

### Flow

1. **Start the job:**
   `ingest_items(board_id: "123", group_id: "topics", on_match: { behaviour: UPSERT, match_column_id: "email" })`
   returns a `job_id` and an `upload_url`. The upload URL is valid for **10 minutes**.
2. **Upload the CSV:**
   - `PUT <upload_url>` with `Content-Type: text/csv`. Success is HTTP 200 with an ETag.
   - **Don't** send an `x-amz-checksum-crc32` header.
3. **Wait for it to finish:** poll `fetch_job_status(job_id)` about **every 10 seconds** until it shows `COMPLETED`, `FAILED` or `REJECTED`.

### CSV rules

- UTF-8, comma-separated, quotes escaped as `""`.
- First header is `name`; the other headers are **exact column IDs** (case-sensitive), not titles.
- **UPSERT behaviour:** an empty cell is ignored; `<NULL>` clears the value.

### Limits

| Item | Limit |
|---|---|
| Rows per job | 10,000 for `ingest_items`; 20,000 for `backfill_items` (one-time, account-admin only) |
| File size | 150 MB |
| Columns | 100, including name |
| Item throughput | Ingest uses up to 19,000 items per account per hour |
| Jobs | The docs conflict: "500 jobs/account/hour" vs "100-call-per-hour" |

### Coverage

- **Supported column types:** Board Relation, Checkbox, Date, Dropdown, Email, Link, Location, Long Text, Number, People, Phone, Status, Text, Timeline.
- **Not supported:** Files and Updates. Notes still need `create_update`.

### Trade-off

Bulk is far fewer API calls. Item-by-item gives you each new item id immediately, which the relation map needs. With bulk, look the ids up afterwards (§10).

---

## 10. Finding existing items (idempotent / re-runnable migration)

Store the Ontraport id in a **Text column** on each board, e.g. `ontraport_id` holding `Contact ID` or `ID`. Then look items up by it, so a re-run updates instead of creating duplicates:

```graphql
query {
  items_page_by_column_values(limit: 50, board_id: 1234567890,
    columns: [{ column_id: "ontraport_id", column_values: ["6158"] }]) {
    cursor
    items { id name }
  }
}
```

- **`limit`:** default 25, **max 500**.
- **Paging:** use `columns` on the first call, then `next_items_page(cursor, limit)` for the rest. A null cursor means there are no more pages.
- **Multiple columns:** every condition must match (AND).
- **How each type is matched:**
  - Text: whole value, case-insensitive.
  - Email: matches the label.
  - Status: matches the label.
  - Numbers: value passed as a string.
  - Date: one ISO value.
- **Can't be used as a lookup key:** Item ID, Formula, Mirror, Connect boards, File, Location and a few others. **Use a Text column as the key.**

---

## 11. Rate limits and errors

### Limits

| Limit | Value |
|---|---|
| Max complexity per single query | 5,000,000 points (`REQUEST_MAX_COMPLEXITY_EXCEEDED`) |
| Complexity per minute (personal token) | 10M combined read+write; 1M for trial, NGO and free accounts (`COMPLEXITY_BUDGET_EXHAUSTED`) |
| Complexity per minute (app token) | 5M read + 5M write |
| Requests per minute | Enterprise 5,000 · Pro 2,500 · other 1,000 |
| Concurrent requests | Enterprise 250 · Pro 100 · other 40 |
| Daily calls (reset at midnight UTC) | Free 200 · Standard/Basic 1,000 · Pro/Trial 10,000 · Enterprise 25,000 (`DAILY_LIMIT_EXCEEDED`) |
| Per IP | 5,000 requests per 10 seconds |
| Board create / duplicate | 40 per minute |

**Failed calls count toward the limits too.** Add `complexity { before after query reset_in_x_seconds }` to a mutation to see the cost.
Rate-limit info comes back in the `RateLimit` / `RateLimit-Policy` headers, plus `Retry-After`.

### Errors

Most errors come back as **HTTP 200** with an `errors` array; check `extensions.code`.

| Error | Meaning | Action |
|---|---|---|
| `ColumnValueException` | Value in the wrong format for the column | Fix the format (§6) |
| `CorrectedValueException` | Wrong value type, e.g. a simple string on a column that doesn't accept it | Use the JSON form |
| `ItemNameTooLongException` | Item name isn't 1–255 characters | Truncate |
| `ItemsLimitationException` | Board has 10,000 items | Split the board |
| `InvalidColumnIdException` / `InvalidBoardIdException` / `InvalidUserIdException` | Wrong id | Re-read the columns |
| `ResourceNotFoundException` | Column or item not found | — |
| 423 | Resource locked | Retry shortly |
| 429 | Rate, concurrency, complexity or IP limit | Wait `Retry-After` / `retry_in_seconds` |
| 500 | Often malformed JSON in `column_values` | Check the JSON, then retry |

The official Python and JavaScript SDKs retry rate-limit, complexity and server errors automatically. The Python SDK retries up to 4 times by default.

### What this means for our volumes

Contacts ~2,474, Students ~2,404, Pipelines ~1,550, plus notes as updates:

- **API calls:** item-by-item is about 6,500 create calls plus one call per note. That's over the **Standard plan's 1,000/day** and fine on **Pro (10,000/day)**.
- **Recommendation:** check the account plan first; use bulk import, or spread the run over several days.

---

## 12. Mapping our data types → monday columns

| Ontraport data (cleaned) | Example | monday column | Conversion needed |
|---|---|---|---|
| Name fields | `First Name`, `Last Name` | `item_name` + Text | Item name = "First Last" (1–255 chars) |
| Email | `Email`, `Email (2)` | Email | `{"email": x, "text": x}` |
| Phone / SMS | `SMS Number`, `Home Phone` | Phone | Normalise to E.164 + `"US"`; invalid numbers are rejected |
| Dates | `2-19-2021 01:38 PM (EST)`, `DOB` | Date | Parse → `YYYY-MM-DD` (+ UTC time) |
| Status-like values | `Student Status`, `Pipeline Stage`, `Lead Stage` | Status | ≤ 40 labels, ≤ 30 chars; `create_labels_if_missing` |
| Multi-value lists | `Contact Tags` (comma-separated) | Dropdown | Split → `labels` list |
| Yes/No | `Student Has Anxiety?` | Checkbox | Yes → `{"checked":"true"}`, No → null |
| Free text (short) | `Address`, `City`, `Zip Code` | Text | Keep the zip as **text** (leading zeros) |
| Free text (long) | descriptions | Long text | **2,000-char limit** |
| Notes (5 note columns) | `All Notes` + author/date/type | **Updates** | Split on the divider; one update per note; `original_creation_date` |
| Links | prefill URLs | Link | Must start with `http(s)://` |
| Team member names | `Owner`, `Student Success Coach` | People (or Text) | Needs a name → monday user id map |
| `Primary Contact` (Students, Pipelines) | `6158: Name (email) - Added …` | Connect boards → Family board | Parse the id → map to the **monday item id** of that contact |
| Copied guardian fields (Students, Pipelines) | `Primary Contact Email`, `Secondary Contact First Name`, … | **Mirror** (from the Family board through Connect boards) | Not written. They show automatically once the link is set (§6.17) |
| Ontraport record id | `Contact ID`, `ID` | Text (`ontraport_id`) | Used for upsert lookups (§10) |
| Placeholders | `[add2]`, `[zip]` | — | Turn on `REMOVE_PLACEHOLDERS` first, or they migrate as text |

---

## 13. Suggested migration order

1. Create the boards, groups and columns. Save the **column ids**, and connect the board-relation columns to the Family board. Then create the **Mirror** columns on the Student and Leads boards that show the family's contact details (§6.17).
2. **Family_Database:** create the Contacts items with an `ontraport_id`, and save `Contact ID → monday item id`.
3. **Student_Database:** create the Students items. Set the Family relation `{"item_ids": [mapped id]}`.
4. **Leads_Pipeline:** create the Pipelines items. Set the Family relation the same way.
5. Post the notes as **updates** on each item, with `original_creation_date`.
6. Verify the counts per board against `Data_Cleaning/*/output/Dimensions/`.

See `RelationShip.md` for the link rules and edge cases: the 22 students and 25 pipelines with no contact (`0:   () - Added 0`).

---

## 14. Gaps still to check

- The multipart field layout for file uploads (`/v2/file`).
- Mirror column: which column types can be mirrored, how many Mirror columns a board allows, whether UI edits write back to the source, and what `allowCreateReflectionColumn` creates. These need the help-center article (blocked to automated access) or a test in the UI. Confirmed: Mirror and Formula values are read-only through the API.
- The full `items_page` / `next_items_page` filter syntax (`query_params`).
- The status/dropdown label structure inside `columns { settings }`.
- Workspace and folder mutations (`create_workspace`, `create_folder`), which weren't fetched.
- The account's **plan**, which sets the daily call limit, and its user list (for People columns).

---

## Sources

- [About the API reference](https://developer.monday.com/api-reference/reference/about-the-api-reference) · [Site index (llms.txt)](https://developer.monday.com/api-reference/llms.txt)
- [Authentication](https://developer.monday.com/api-reference/docs/authentication) · [API versioning](https://developer.monday.com/api-reference/docs/api-versioning)
- [Boards](https://developer.monday.com/api-reference/reference/boards) · [Groups](https://developer.monday.com/api-reference/reference/groups) · [Columns](https://developer.monday.com/api-reference/reference/columns) · [Column types](https://developer.monday.com/api-reference/reference/column-types-reference) · [Get column type schema](https://developer.monday.com/api-reference/reference/get-column-type-schema)
- [Items](https://developer.monday.com/api-reference/reference/items) · [Subitems](https://developer.monday.com/api-reference/reference/subitems) · [Items page by column values](https://developer.monday.com/api-reference/reference/items-page-by-column-values) · [Updates](https://developer.monday.com/api-reference/reference/updates)
- Columns: [Text](https://developer.monday.com/api-reference/reference/text) · [Long text](https://developer.monday.com/api-reference/reference/long-text) · [Numbers](https://developer.monday.com/api-reference/reference/number) · [Date](https://developer.monday.com/api-reference/reference/date) · [Phone](https://developer.monday.com/api-reference/reference/phone) · [Email](https://developer.monday.com/api-reference/reference/email) · [Link](https://developer.monday.com/api-reference/reference/link) · [Status](https://developer.monday.com/api-reference/reference/status) · [Dropdown](https://developer.monday.com/api-reference/reference/dropdown) · [People](https://developer.monday.com/api-reference/reference/people) · [Checkbox](https://developer.monday.com/api-reference/reference/checkbox) · [Country](https://developer.monday.com/api-reference/reference/country) · [Location](https://developer.monday.com/api-reference/reference/location) · [Timeline](https://developer.monday.com/api-reference/reference/timeline) · [Connect boards](https://developer.monday.com/api-reference/reference/connect) · [Mirror](https://developer.monday.com/api-reference/reference/mirror) · [Formula](https://developer.monday.com/api-reference/reference/formula) · [Files](https://developer.monday.com/api-reference/reference/files)
- [Importing items in bulk](https://developer.monday.com/api-reference/docs/importing-items-in-bulk)
- [Rate limits](https://developer.monday.com/api-reference/docs/rate-limits) · [Complexity](https://developer.monday.com/api-reference/reference/complexity) · [Error handling](https://developer.monday.com/api-reference/docs/error-handling) · [Optimizing API usage](https://developer.monday.com/api-reference/docs/optimizing-api-usage) · [Python SDK](https://developer.monday.com/api-reference/docs/python-sdk)
