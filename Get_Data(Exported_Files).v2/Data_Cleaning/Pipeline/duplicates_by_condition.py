"""Stage 3 – flag duplicate pipeline records using condition blocks (detect only).

Reads the Stage 2 output (merged notes). Blocks run in priority order (A -> B -> C); a row
flagged by an earlier block is excluded from later blocks. Values are compared
trimmed and case-insensitive; blank values never count as a match.

Output: output/Stage_3/Duplicates_by_Conditions.csv + Duplicates_by_Conditions.md
"""
import csv

import pandas as pd

import handler

CONDITION_BLOCKS = [
    {
        "name": "Block A: Primary Contact Email + Secondary Contact Email",
        "kind": "and",
        "fields": ["Primary Contact Email", "Secondary Contact Email"],
    },
    {
        "name": "Block B: Primary Contact First Name + Primary Contact Last Name + "
                "Secondary Contact First Name + Secondary Contact Last Name",
        "kind": "and",
        "fields": ["Primary Contact First Name", "Primary Contact Last Name",
                   "Secondary Contact First Name", "Secondary Contact Last Name"],
    },
    {
        "name": "Block C: (Primary Contact SMS Number or Primary Contact Home Phone or "
                "Primary Contact Address) + (Secondary Contact SMS Number or "
                "Secondary Contact Home Phone or Secondary Contact Address)",
        "kind": "or_and_or",
        "group_a": ["Primary Contact SMS Number", "Primary Contact Home Phone", "Primary Contact Address"],
        "group_b": ["Secondary Contact SMS Number", "Secondary Contact Home Phone", "Secondary Contact Address"],
    },
]

ID_COL = "ID"
UID_COL = "Unique ID"
FIRST_NAME_COL = "Primary Contact First Name"
LAST_NAME_COL = "Primary Contact Last Name"
EXTRA_CONTEXT_COLS = ("Web Inquiry - Student Name", "Date Added")


# ── Matching ────────────────────────────────────────────────────────────────
def _norm_value(value):
    """Normalize for comparison; blank/NaN values never count as a match."""
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return None
    text = str(value).strip().lower()
    return text or None


class _UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[ra] = rb


def _group_by_key(df, fields):
    """Rows sharing the same non-blank value on EVERY field (AND)."""
    if any(c not in df.columns for c in fields):
        return []
    groups = {}
    for i in range(len(df)):
        key = tuple(_norm_value(df.at[i, c]) for c in fields)
        if any(v is None for v in key):
            continue
        groups.setdefault(key, []).append(i)
    return [sorted(idxs) for idxs in groups.values() if len(idxs) > 1]


def _group_by_or_and_or(df, group_a_fields, group_b_fields):
    """Rows linked when they share a value on ANY group_a field AND ANY group_b
    field. Returns connected components with more than one member."""
    n = len(df)
    group_a_fields = [c for c in group_a_fields if c in df.columns]
    group_b_fields = [c for c in group_b_fields if c in df.columns]
    if not group_a_fields or not group_b_fields:
        return []

    def build_index(cols):
        index = {}
        for col in cols:
            for i, v in enumerate(df[col]):
                key = _norm_value(v)
                if key is None:
                    continue
                index.setdefault((col, key), []).append(i)
        return index

    def matches_for(i, index, cols):
        matched = set()
        for col in cols:
            key = _norm_value(df.at[i, col])
            if key is None:
                continue
            for j in index.get((col, key), ()):
                if j != i:
                    matched.add(j)
        return matched

    index_a = build_index(group_a_fields)
    index_b = build_index(group_b_fields)

    uf = _UnionFind(n)
    for i in range(n):
        a_matches = matches_for(i, index_a, group_a_fields)
        if not a_matches:
            continue
        b_matches = matches_for(i, index_b, group_b_fields)
        for j in a_matches & b_matches:
            if j > i:
                uf.union(i, j)

    groups = {}
    for i in range(n):
        groups.setdefault(uf.find(i), []).append(i)
    return [sorted(idxs) for idxs in groups.values() if len(idxs) > 1]


def run_blocks(df, blocks=CONDITION_BLOCKS):
    """Returns [(block name, header fields, [row-index groups])]."""
    df = df.reset_index(drop=True)
    seen = set()
    results = []
    for block in blocks:
        if block["kind"] == "and":
            header_fields = block["fields"]
            groups = _group_by_key(df, header_fields)
        else:
            header_fields = block["group_a"] + block["group_b"]
            groups = _group_by_or_and_or(df, block["group_a"], block["group_b"])

        filtered = []
        for idxs in groups:
            remaining = [i for i in idxs if i not in seen]
            if len(remaining) > 1:
                filtered.append(remaining)
        for idxs in filtered:
            seen.update(idxs)

        rows = sum(len(g) for g in filtered)
        print(f"Filter: {block['name']}: {len(filtered)} duplicate group(s), {rows} row(s)")
        results.append((block["name"], header_fields, filtered))
    return results


# ── Output ──────────────────────────────────────────────────────────────────
def _block_header(header_fields):
    """Group, Unique ID, ID, First/Last Name, context columns, then the block's fields."""
    base = ["Group", UID_COL, ID_COL, FIRST_NAME_COL, LAST_NAME_COL]
    extra = [f for f in header_fields if f not in (FIRST_NAME_COL, LAST_NAME_COL)]
    return base + list(EXTRA_CONTEXT_COLS) + extra


def export_csv(df, results, output_path):
    """Stacked layout: filter-name row -> header -> rows per group -> blank rows."""
    df = df.reset_index(drop=True)
    handler.ensure_dir(output_path.parent)
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for name, header_fields, groups in results:
            writer.writerow([f"Filter: {name}"])
            if not groups:
                writer.writerow(["No duplicates found."])
            else:
                header = _block_header(header_fields)
                writer.writerow(header)
                for group_num, idxs in enumerate(groups, start=1):
                    for i in idxs:
                        row = df.iloc[i]
                        writer.writerow([group_num] + [row.get(c, "") for c in header[1:]])
                    writer.writerow([])
            writer.writerow([])
            writer.writerow([])
    print(f"Exported CSV to: {output_path}")


def build_report(df, results):
    df = df.reset_index(drop=True)
    total_rows = sum(len(g) for _, _, groups in results for g in groups)
    lines = [
        "# Pipeline – Stage 3: Duplicates by Conditions",
        "",
        f"- Input file: `Stage_2/{handler.STAGE2_CSV.name}`",
        f"- Rows checked: **{len(df)}** (detect only, nothing removed)",
        f"- Rows flagged across all blocks: **{total_rows}**",
        f"- Output file: `{handler.STAGE3_CSV.name}`",
        "",
    ]
    for name, header_fields, groups in results:
        lines += [f"## Filter: {name}", "",
                  f"- Duplicate groups: **{len(groups)}**",
                  f"- Duplicate rows: **{sum(len(g) for g in groups)}**", ""]
        if not groups:
            continue
        header = _block_header(header_fields)
        lines.append("| " + " | ".join(header) + " |")
        lines.append("|" + "---|" * len(header))
        for group_num, idxs in enumerate(groups, start=1):
            for i in idxs:
                row = df.iloc[i]
                values = [group_num] + [row.get(c, "") for c in header[1:]]
                lines.append("| " + " | ".join(str(v) for v in values) + " |")
        lines.append("")
    return lines


def run():
    print("=" * 60)
    print("PIPELINE - STAGE 3: Duplicates by conditions")
    print("=" * 60)

    df = handler.load_csv(handler.STAGE2_CSV)
    results = run_blocks(df)

    export_csv(df, results, handler.STAGE3_CSV)
    handler.write_markdown(build_report(df, results), handler.STAGE3_MD)
    return results


if __name__ == "__main__":
    run()
