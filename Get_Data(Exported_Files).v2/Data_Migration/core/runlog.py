"""Run log — every migrate / verify / test-case run appends one section to MIGRATED_ITEMS_LOGS.md (project root).

    with runlog.capture("migrate.py --records ...") as run:
        ...                      # everything printed is kept
        run.note("extra line")
    → the section holds: time, command, input files, environment, the printed output, and every migration_log.csv
      row written during the run (issue type, record, field, value, detail).
"""
import contextlib
import csv
import io
import sys
from datetime import datetime

import config

LOG_MD = config.PROJECT_DIR / "MIGRATED_ITEMS_LOGS.md"
HEADER = ("# Migrated items — run logs\n\nOne section per run, newest at the bottom. Written by the scripts "
          "(`core/runlog.py`); every issue row comes from `Data_Migration/output/migration_log.csv`.\n")


class _Tee(io.TextIOBase):
    def __init__(self, *streams):
        self.streams = streams

    def write(self, s):
        for st in self.streams:
            st.write(s)
        return len(s)

    def flush(self):
        for st in self.streams:
            st.flush()


def _log_rows():
    p = config.MIGRATION_LOG_CSV
    return list(csv.DictReader(open(p, encoding="utf-8-sig"))) if p.exists() else []


class _Run:
    def __init__(self, title):
        self.title, self.notes, self.buf = title, [], io.StringIO()

    def note(self, line):
        self.notes.append(line)


@contextlib.contextmanager
def capture(title):
    run = _Run(title)
    before = len(_log_rows())
    old = sys.stdout
    sys.stdout = _Tee(old, run.buf)
    start = datetime.now()
    status = "OK"
    try:
        yield run
    except SystemExit as e:
        status = f"STOPPED: {e}"
        raise
    except Exception as e:                                   # noqa: BLE001 — record, then re-raise
        status = f"ERROR: {type(e).__name__}: {e}"
        raise
    finally:
        sys.stdout = old
        new = _log_rows()[before:] if len(_log_rows()) >= before else _log_rows()
        _write(run, start, status, new)


def _write(run, start, status, new_rows):
    from collections import Counter
    L = [f"\n## {start:%m/%d/%Y %H:%M:%S} — {run.title}", "",
         f"- Command: `python {' '.join(sys.argv)}`",
         f"- Environment: {config.ENVIRONMENT} · input: "
         + ", ".join(f"{k} = `{str(v).split('Data_Cleaning')[-1].lstrip(chr(92) + '/')}`" for k, v in config.INPUT_FILES.items()),
         f"- Finished: {datetime.now():%H:%M:%S} · status: **{status}**"]
    L += [f"- {n}" for n in run.notes]
    out = run.buf.getvalue().strip()
    if out:
        L += ["", "Output:", "", "```", out[-6000:], "```"]
    if new_rows:
        c = Counter(r["issue_type"] for r in new_rows)
        L += ["", f"Issues logged in this run ({len(new_rows)}): " + " · ".join(f"{k} {n}" for k, n in c.most_common()),
              "", "| Issue | File | Ontraport ID | Field | Value | Detail |", "|---|---|---|---|---|---|"]
        for r in new_rows[:400]:
            cell = lambda x: str(x or "").replace("|", "/").replace("\r", " ").replace("\n", " ")[:120]
            L.append(f"| {r['issue_type']} | {r['file']} | {r['ontraport_id']} | {cell(r['field'])} | "
                     f"{cell(r['value'])} | {cell(r['detail'])} |")
        if len(new_rows) > 400:
            L.append(f"| … | {len(new_rows) - 400} more in migration_log.csv | | | | |")
    first = not LOG_MD.exists()
    with open(LOG_MD, "a", encoding="utf-8") as f:
        if first:
            f.write(HEADER)
        f.write("\n".join(L) + "\n")
