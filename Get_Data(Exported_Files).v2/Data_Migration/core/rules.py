"""Common rules from guide tab '4 COMMON RULES' (C1–C25; guide 12/09/26 rev 9).

Each function names the rule it implements. Column rules in B1–B5 win over
these when they say something different (tab 4, row 2).
"""
import re
from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo

EASTERN = ZoneInfo("America/New_York")

# ── C2 Tidy text ────────────────────────────────────────────────────────────
# 'Â' + a non-breaking space is ONE broken character (rev 9: 4 email values) → 'Â' is in the first set too.
_MOJIBAKE = re.compile("[âÃðÂ][\u0080-ÿ‐-›€™Œ-ž]")


def _repair_run(m):
    """One run of non-ASCII characters: UTF-8 bytes that were read as Windows-1252 → the real character(s).
    A run that is not such damage (e.g. a real 'é' or '’') stays as it is."""
    run = m.group(0)
    try:
        return run.encode("cp1252").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return run


def tidy(value):
    """C2, in this order (rev 9): 1) repair broken characters FIRST (UTF-8 read as Windows-1252),
    2) remove the text _x000D_, 3) non-breaking spaces → normal spaces, 4) trim."""
    if value is None:
        return ""
    text = str(value)
    if _MOJIBAKE.search(text):
        try:
            import ftfy  # optional, better repair when installed
            text = ftfy.fix_text(text)
        except ImportError:
            text = re.sub(r"[^\x00-\x7f]+", _repair_run, text)   # each non-ASCII run on its own
    return text.replace("_x000D_", "").replace(" ", " ").strip()


def blank(value):
    return value is None or str(value).strip() == ""


# ── C3 Phones ───────────────────────────────────────────────────────────────
def phone(value):
    """C3: digits only; 10 → '+1'+digits; 11 starting with 1 → '+'+digits; else digits as they are.
    Returns (phone_string, ok). ok=False → if Monday rejects it: Legacy Note + INVALID_FORMAT."""
    digits = re.sub(r"\D", "", str(value or ""))
    if not digits:
        return "", True
    if len(digits) == 10:
        return "+1" + digits, True
    if len(digits) == 11 and digits.startswith("1"):
        return "+" + digits, True
    return digits, False


# ── C4 Dates ────────────────────────────────────────────────────────────────
_MDY = re.compile(r"^\s*(\d{1,2})[-/](\d{1,2})[-/](\d{4})")
_ISO = re.compile(r"^\s*(\d{4})-(\d{2})-(\d{2})")


def to_date(value):
    """C4: export date → datetime.date (date only). Accepts 'M-D-YYYY[ hh:mm AM (EDT)]',
    'M/D/YYYY', 'YYYY-MM-DD'. Returns None if blank or not a date."""
    if blank(value):
        return None
    text = str(value).strip()
    m = _MDY.match(text)
    try:
        if m:
            return date(int(m.group(3)), int(m.group(1)), int(m.group(2)))
        m = _ISO.match(text)
        if m:
            return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return None
    return None


def unix_to_date(value):
    """C4: Unix seconds (only Contacts 'Date Added (Unix)') → date in America/New_York."""
    if blank(value):
        return None
    try:
        return datetime.fromtimestamp(int(float(value)), tz=timezone.utc).astimezone(EASTERN).date()
    except (ValueError, OverflowError, OSError):
        return None


def iso(d):
    """Date → 'YYYY-MM-DD' for Monday (C4)."""
    return d.isoformat() if d else ""


def mdy(d):
    """C15 / C16 (rev 9, Michelle 11/30): dates written in Legacy Note lines and Update headers are MM/DD/YYYY
    (e.g. 03/04/2019 = March 4, 2019)."""
    return d.strftime("%m/%d/%Y") if d else ""


# ── C5 Bulk-import dates ────────────────────────────────────────────────────
BULK_IMPORT_DATES = {
    "Contacts": {date(2021, 5, 10), date(2021, 5, 17)},
    "Students": {date(2021, 5, 10), date(2021, 5, 17)},
    "Pipelines": {date(2022, 4, 7)},
}


def is_bulk_import(file, d):
    """C5: True if d is a bulk-import 'Date Added' date for that file."""
    return d in BULK_IMPORT_DATES.get(file, set())


# ── C6 Date inside Calendly text ────────────────────────────────────────────
_MONTHS = {m: i for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july", "august",
     "september", "october", "november", "december"], 1)}
_CAL_MDY = re.compile(r"(\d{1,2})/(\d{1,2})/(\d{4})")
_CAL_NAMED = re.compile(r"([A-Za-z]+)\s+(\d{1,2}),\s*(\d{4})")


def calendly_date(text):
    """C6: date after 'Date/Time :' on the first line: 'M/D/YYYY' or 'Monthname D, YYYY'."""
    if blank(text):
        return None
    first = str(text).splitlines()[0]
    if "Date/Time" not in first:
        return None
    after = first.split(":", 1)[1] if ":" in first else first
    m = _CAL_MDY.search(after)
    try:
        if m:
            return date(int(m.group(3)), int(m.group(1)), int(m.group(2)))
        for m in _CAL_NAMED.finditer(after):
            month = _MONTHS.get(m.group(1).lower())
            if month:
                return date(int(m.group(3)), month, int(m.group(2)))
    except ValueError:
        return None
    return None


# ── C7 Family number ────────────────────────────────────────────────────────
def family_number(primary_contact):
    """C7: number before the first ':' in 'Primary Contact' ('0' = no family). None if absent."""
    if blank(primary_contact):
        return None
    head = str(primary_contact).split(":", 1)[0].strip()
    return head if head.isdigit() else None


# ── C10 Yes / No ────────────────────────────────────────────────────────────
def is_yes(value):
    """C10: checkbox is checked only for 'Yes' or 'Y'. 'No' also means 'not answered'."""
    return str(value or "").strip().lower() in {"yes", "y"}


# ── C11 Multi-choice ────────────────────────────────────────────────────────
def split_multi(value, sep=","):
    """C11: split on separators that are NOT inside ( ); trim; drop blanks and duplicates."""
    if blank(value):
        return []
    parts, buf, depth = [], [], 0
    text = str(value)
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        if depth == 0 and text.startswith(sep, i):
            parts.append("".join(buf))
            buf = []
            i += len(sep)
            continue
        buf.append(ch)
        i += 1
    parts.append("".join(buf))
    out = []
    for p in (x.strip() for x in parts):
        if p and p not in out:
            out.append(p)
    return out


# ── C12 Labels ──────────────────────────────────────────────────────────────
def match_label(value, labels):
    """C12: the label equal to value ignoring case, else None (caller: blank + Legacy Note + UNKNOWN_VALUE)."""
    if blank(value):
        return None
    key = str(value).strip().lower()
    for label in labels:
        if label.lower() == key:
            return label
    return None


# ── Numbers: 0 = blank (Data Facts) ─────────────────────────────────────────
def number(value, zero_values=("0",)):
    """Numbers column value as text; Ontraport's 0 (and listed zero_values) → blank."""
    if blank(value):
        return ""
    text = str(value).strip().replace(",", "").lstrip("$")
    try:
        f = float(text)
    except ValueError:
        return None                     # not a number → caller logs INVALID_FORMAT
    if f == 0 or text in zero_values:
        return ""
    return str(int(f)) if f.is_integer() else str(f)


# ── Zip codes (Data Facts / B1 #53) ─────────────────────────────────────────
def zipcode(value):
    """Zip read as text; a 4-digit number gets a leading 0."""
    text = str(value or "").strip()
    return "0" + text if re.fullmatch(r"\d{4}", text) else text


def email(value):
    """Emails: trim + lower-case (B1/B2 'Trim + lower-case')."""
    return str(value or "").strip().lower()


# ── C14 New IDs ─────────────────────────────────────────────────────────────
def account_id(n):
    return f"A-{n:06d}"


def student_id(n):
    return f"S-{n:06d}"


# ── C24 Percentiles → number (Test Scores 'Composite Percentile') ─────────
_FIRST_INT = re.compile(r"\d+")
_ONE_PERCENTILE = re.compile(r"^\s*(\d+)\s*(st|nd|rd|th)?\s*%?\s*$", re.I)


def percentile(value):
    """C24: returns (number_text or None, note_text or None, unknown).
    First whole number in the text ('84th' → 84, '1st' → 1; 0 → blank). If the text holds more than that one number
    and its ending (e.g. '99th NRSP, 96th UP') → also the note 'Composite Percentile (Ontraport): <full text>'.
    No number at all → (None, note, True): blank + the same note + the caller logs UNKNOWN_VALUE."""
    if blank(value):
        return None, None, False
    text = str(value).strip()
    m = _FIRST_INT.search(text)
    note = None if _ONE_PERCENTILE.match(text) else f"Composite Percentile (Ontraport): {text}"
    if not m:
        return None, note, True
    n = int(m.group(0))
    return (str(n) if n else None), note, False


# ── C25 Values Monday rejects — checks BEFORE sending ───────────────────────
_EMAIL_OK = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def valid_email(value):
    """C25: one '@' with a dot after it and no spaces."""
    return bool(_EMAIL_OK.match(str(value or "").strip()))


def valid_link(value):
    """C25: starts with http:// or https://."""
    return str(value or "").strip().lower().startswith(("http://", "https://"))


# ── C22 Very long text ──────────────────────────────────────────────────────
LONG_TEXT_LIMIT = 2000


def fit_long_text(value, column_name):
    """C22: returns (column_value, full_text_update_or_None)."""
    text = str(value or "")
    if len(text) <= LONG_TEXT_LIMIT:
        return text, None
    return text[:1900] + " … (full text in Updates)", f"[{column_name} — full text]\n{text}"


# ── C15 Legacy Note ─────────────────────────────────────────────────────────
def legacy_note(lines):
    """C15: one line per NON-BLANK value '<Label>: <value>', in the given order (tab 7)."""
    return "\n".join(f"{label}: {value}" for label, value in lines if not blank(value))
