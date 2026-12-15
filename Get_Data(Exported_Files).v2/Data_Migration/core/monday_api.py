"""Monday GraphQL client (guide tab 5): batching with aliases, retry on limits, dry run.

    api = MondayAPI()                      # DRY_RUN from config: no network writes
    ids = api.batch_mutations([...])       # list of mutation strings → list of results
"""
import json
import time

import requests

import config

LIMIT_CODES = ("COMPLEXITY_BUDGET_EXHAUSTED", "Minute limit rate exceeded",
               "Concurrency limit exceeded", "DAILY_LIMIT_EXCEEDED", "RATE_LIMIT_EXCEEDED")


class MondayAPIError(RuntimeError):
    pass


def gql_str(value):
    """Quote a Python value as a GraphQL string literal (JSON escaping is valid GraphQL)."""
    return json.dumps(value, ensure_ascii=False)


class MondayAPI:
    def __init__(self, dry_run=None, max_retries=8):
        self.dry_run = config.DRY_RUN if dry_run is None else dry_run
        self.max_retries = max_retries
        self.calls = 0
        if not self.dry_run:
            self.session = requests.Session()
            self.session.headers.update({
                "Authorization": config.api_token(),
                "API-Version": config.API_VERSION,
                "Content-Type": "application/json",
            })

    def query(self, gql, variables=None):
        """One API call. Waits and retries on limit errors (tab 5 'Retry')."""
        if self.dry_run:
            return {"dry_run": True, "query": gql}
        for attempt in range(self.max_retries):
            try:
                resp = self.session.post(config.API_URL, json={"query": gql, "variables": variables or {}},
                                         timeout=120)
            except (requests.ConnectionError, requests.Timeout):     # connection reset / timeout → wait, retry
                time.sleep(min(60, 5 * (attempt + 1)))
                continue
            self.calls += 1
            body = resp.json() if resp.content else {}
            errors = body.get("errors") or []
            text = json.dumps(errors) + resp.text[:500]
            if resp.status_code == 429 or any(code in text for code in LIMIT_CODES):
                wait = _retry_seconds(resp, errors, attempt)
                time.sleep(wait)
                continue
            if resp.status_code >= 500 or resp.status_code == 423:
                time.sleep(min(60, 5 * (attempt + 1)))
                continue
            if errors:
                raise MondayAPIError(json.dumps(errors, ensure_ascii=False)[:2000])
            return body.get("data", {})
        raise MondayAPIError(f"Gave up after {self.max_retries} retries: {gql[:200]}")

    def batch_mutations(self, mutations):
        """Run up to config.BATCH_SIZE mutations per request using aliases m0, m1, …
        mutations: list of strings like 'create_item(board_id: 1, item_name: "x") { id }'.
        Returns results in the same order."""
        results = []
        for start in range(0, len(mutations), config.BATCH_SIZE):
            chunk = mutations[start:start + config.BATCH_SIZE]
            body = "\n".join(f"m{i}: {m}" for i, m in enumerate(chunk))
            data = self.query(f"mutation {{\n{body}\n}}")
            results += [data.get(f"m{i}") if isinstance(data, dict) else None for i in range(len(chunk))]
        return results


def _retry_seconds(resp, errors, attempt):
    for e in errors:
        ext = e.get("extensions", {}) if isinstance(e, dict) else {}
        for key in ("retry_in_seconds", "retryAfterMs"):
            if key in ext:
                return float(ext[key]) / (1000 if key == "retryAfterMs" else 1) + 1
    header = resp.headers.get("Retry-After")
    if header and header.isdigit():
        return int(header) + 1
    return min(120, 10 * (attempt + 1))


# ── Mutation builders (tab 5 LOAD ORDER) ────────────────────────────────────
def create_item(board_id, group_id, item_name, column_values):
    return (f"create_item(board_id: {int(board_id)}, group_id: {gql_str(group_id)}, "
            f"item_name: {gql_str(item_name)}, column_values: {gql_str(json.dumps(column_values))}, "
            f"create_labels_if_missing: {str(config.CREATE_LABELS_IF_MISSING).lower()}) {{ id }}")


def create_subitem(parent_item_id, item_name, column_values):
    return (f"create_subitem(parent_item_id: {int(parent_item_id)}, item_name: {gql_str(item_name)}, "
            f"column_values: {gql_str(json.dumps(column_values))}, "
            f"create_labels_if_missing: {str(config.CREATE_LABELS_IF_MISSING).lower()}) {{ id board {{ id }} }}")


def change_multiple_column_values(board_id, item_id, column_values):
    return (f"change_multiple_column_values(board_id: {int(board_id)}, item_id: {int(item_id)}, "
            f"column_values: {gql_str(json.dumps(column_values))}, "
            f"create_labels_if_missing: {str(config.CREATE_LABELS_IF_MISSING).lower()}) {{ id }}")


def create_update(item_id, body_text):
    """Update body is HTML: line break → <br> (tab 5 L7)."""
    from core.monday_values import keep_angle_text           # '<word' in an old note must not be dropped
    html = keep_angle_text(body_text).replace("\r\n", "\n").replace("\n", "<br>")
    return f"create_update(item_id: {int(item_id)}, body: {gql_str(html)}) {{ id }}"
