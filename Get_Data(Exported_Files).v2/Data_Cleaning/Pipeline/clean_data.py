"""Stage 4 – clean the data: Ontraport template placeholders.

Placeholders are unfilled merge tags such as [add2], [zip], [lastname2].

REMOVE_PLACEHOLDERS = False (current setting): FLAG ONLY – the data is not
changed; every cell containing a placeholder is listed with the value it
would become if removal were switched on.

REMOVE_PLACEHOLDERS = True: the tags are removed wherever they appear:
    "[add2]"               -> blank
    "[lastname2]Lindeman"  -> "Lindeman"
    "...&add2=[add2]&..."  -> "...&add2=&..."

Only the tags listed in PLACEHOLDERS are handled, so real bracketed text in
notes (e.g. "[4/12]") is never touched. Any other [lowercase] tag that is
found is listed in the report for review.

Output: output/Stage_4/Cleaned_Data.csv   (data; unchanged while flag-only)
        output/Stage_4/Cleaned_Data.md    (summary report)
        output/Stage_4/Flagged_Placeholders.csv  (flag-only)  or
        output/Stage_4/Removed_Placeholders.csv  (removal on)
            -> one row per cell: IDs, column, placeholder, original value,
               value after removal
"""
import re
from collections import Counter

import pandas as pd

import handler

# ── Settings ────────────────────────────────────────────────────────────────
REMOVE_PLACEHOLDERS = False   # False = flag only (data unchanged); True = remove

_FIELDS = ["firstname", "lastname", "email", "sms", "add1", "add2",
           "city", "state", "zip", "country", "uniqueid"]
PLACEHOLDERS = _FIELDS + [f"{f}2" for f in _FIELDS]

CHANGE_LOG_CSV = handler.STAGE4_DIR / (
    "Removed_Placeholders.csv" if REMOVE_PLACEHOLDERS else "Flagged_Placeholders.csv")

PLACEHOLDER_RE = re.compile(r"\[(?:" + "|".join(PLACEHOLDERS) + r")\]")
POSSIBLE_TAG_RE = re.compile(r"\[[a-z]+\d*\]")

AFTER_COL = "Value After Removal"


def process_placeholders(df, remove=REMOVE_PLACEHOLDERS):
    """Return (output_df, stats, log_df). The log has one row per cell that
    contains a placeholder: record IDs, column, placeholder(s), original value
    and the value after removal. With remove=False the data is returned unchanged."""
    out = df.copy()
    log = []
    found = Counter()       # (column, placeholder) -> occurrences
    emptied = Counter()     # column -> cells that are / would be blank
    changed = Counter()     # column -> cells containing a placeholder
    unknown = Counter()     # other [tags], never touched

    for col in out.columns:
        series = out[col]
        if series.dtype != object:
            continue
        text = series.dropna().astype(str)
        for value in text[text.str.contains(POSSIBLE_TAG_RE)]:
            for tag in POSSIBLE_TAG_RE.findall(value):
                if not PLACEHOLDER_RE.fullmatch(tag):
                    unknown[(col, tag)] += 1
        hits = text[text.str.contains(PLACEHOLDER_RE)]
        if hits.empty:
            continue

        for value in hits:
            for tag in PLACEHOLDER_RE.findall(value):
                found[(col, tag)] += 1

        after = hits.str.replace(PLACEHOLDER_RE, "", regex=True).str.strip()
        blank = after == ""
        emptied[col] += int(blank.sum())
        changed[col] += len(hits)
        if remove:
            out.loc[after.index, col] = after.where(~blank, pd.NA)

        for idx, original in hits.items():
            new = after[idx]
            if remove:
                action = "Removed – cell emptied" if new == "" else "Removed – data kept"
            else:
                action = ("FLAGGED – not removed (placeholder only)" if new == ""
                          else "FLAGGED – not removed (placeholder + data)")
            entry = {c: df.at[idx, c] for c in _id_columns(df)}
            entry.update({
                "Column": col,
                "Placeholder": ", ".join(PLACEHOLDER_RE.findall(original)),
                "Original Value": original,
                AFTER_COL: new,
                "Action": action,
                "Check": "OK" if _only_tags_removed(original, new) else "REVIEW",
            })
            log.append(entry)

    stats = {"found": found, "emptied": emptied, "changed": changed, "unknown": unknown}
    return out, stats, pd.DataFrame(log)


def _id_columns(df):
    """Record identifiers written to the log so each cell can be traced."""
    cols = [handler.ROW_ID_COL, "Unique ID"]
    return [c for c in dict.fromkeys(cols) if c in df.columns]


def _only_tags_removed(original, new):
    """True when the value after removal is exactly the original with the
    placeholder tags taken out (outer spaces trimmed) – no real data lost."""
    return PLACEHOLDER_RE.sub("", original).strip() == new


def _md(value, limit=None):
    """Make a value safe for a markdown table cell."""
    text = str(value).replace("\n", " ").replace("|", "\\|")
    if limit and len(text) > limit:
        text = text[:limit] + "…"
    return text


def build_report(df, stats, log, remove=REMOVE_PLACEHOLDERS):
    found, emptied, changed, unknown = (stats[k] for k in ("found", "emptied", "changed", "unknown"))
    review = int((log["Check"] != "OK").sum()) if not log.empty else 0
    per_tag = Counter()
    for (_, tag), n in found.items():
        per_tag[tag] += n
    verb = "Removed" if remove else "Flagged"

    lines = [
        f"# {handler.BASE_DIR.name} – Stage 4: Cleaned Data",
        "",
        f"- Mode: **{'REMOVE placeholders' if remove else 'FLAG ONLY – data not changed'}** "
        f"(`REMOVE_PLACEHOLDERS = {remove}` in `clean_data.py`)",
        f"- Input file: `{handler.STAGE4_INPUT_CSV.parent.name}/{handler.STAGE4_INPUT_CSV.name}`",
        f"- Rows x Columns: **{df.shape[0]} x {df.shape[1]}** (unchanged)",
        f"- Placeholders {verb.lower()}: **{sum(found.values())}**",
        f"- Cells with placeholders: **{sum(changed.values())}** "
        f"(placeholder only: {sum(emptied.values())}, "
        f"placeholder + real data: {sum(changed.values()) - sum(emptied.values())})",
        f"- Output file: `{handler.STAGE4_CSV.name}`",
        f"- Full cell list: `{CHANGE_LOG_CSV.name}` (original value + value after removal)",
        f"- Safety check (only placeholder text would be removed): "
        f"**{'all OK' if review == 0 else f'{review} cell(s) need REVIEW'}**",
        "",
        f"## {verb} placeholders",
        "",
    ]
    if per_tag:
        lines += [f"| Placeholder | {verb} |", "|---|---|"]
        lines += [f"| `{tag}` | {n} |" for tag, n in per_tag.most_common()]
    else:
        lines.append("None found.")

    lines += ["", "## By column", ""]
    if changed:
        lines += ["| Column | Cells | Placeholder Only | Placeholder + Data |", "|---|---|---|---|"]
        for col, n in changed.most_common():
            lines.append(f"| {_md(col)} | {n} | {emptied[col]} | {n - emptied[col]} |")
    else:
        lines.append("None.")

    kept = log[log[AFTER_COL] != ""] if not log.empty else log
    lines += ["", "## Cells with placeholder + real data (real data is always kept)", ""]
    if not kept.empty:
        ids = _id_columns(df)
        lines += ["| " + " | ".join(ids + ["Column", "Original Value", AFTER_COL, "Check"]) + " |",
                  "|" + "---|" * (len(ids) + 4)]
        for _, r in kept.iterrows():
            lines.append("| " + " | ".join(
                [_md(r[c]) for c in ids] +
                [_md(r["Column"]), f"`{_md(r['Original Value'], 120)}`",
                 f"`{_md(r[AFTER_COL], 120)}`", r["Check"]]) + " |")
    else:
        lines.append("None.")

    lines += ["", "## Other [tags] found – not touched, please review", ""]
    if unknown:
        lines += ["| Column | Tag | Count |", "|---|---|---|"]
        lines += [f"| {_md(col)} | `{tag}` | {n} |" for (col, tag), n in unknown.most_common()]
    else:
        lines.append("None.")
    lines.append("")
    return lines


def run():
    mode = "remove placeholders" if REMOVE_PLACEHOLDERS else "flag placeholders only"
    print("=" * 60)
    print(f"{handler.BASE_DIR.name.upper()} - STAGE 4: Clean data ({mode})")
    print("=" * 60)

    df = handler.load_csv(handler.STAGE4_INPUT_CSV)
    out, stats, log = process_placeholders(df)
    count = sum(stats["found"].values())
    cells = sum(stats["changed"].values())
    review = int((log["Check"] != "OK").sum()) if not log.empty else 0
    verb = "removed" if REMOVE_PLACEHOLDERS else "flagged (not removed)"
    print(f"Placeholders {verb}: {count} in {cells} cell(s) | Safety check REVIEW: {review}")

    handler.export_csv(out, handler.STAGE4_CSV)
    handler.export_csv(log, CHANGE_LOG_CSV)
    handler.write_markdown(build_report(out, stats, log), handler.STAGE4_MD)
    return df, out, count, cells


if __name__ == "__main__":
    run()
