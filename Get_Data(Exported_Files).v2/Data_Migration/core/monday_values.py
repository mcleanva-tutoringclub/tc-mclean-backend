"""column_values JSON per Monday column type (guide tab 5 'VALUE FORMATS').

value(monday_type, v) returns the JSON-able value for one column, or None when
the column must be LEFT OUT (blank value — tab 5: 'Leave the column out').
Mirror and formula are never written.
"""


import re

# Monday treats '<' + letter as an HTML tag and DROPS it with the text up to '>' (tested 10 Dec 2026:
# "Email: <Contact's+E-mail>" was stored as "Email:"). A zero-width space after '<' keeps the text exactly as it looks
# (rule 'Nothing is lost'); removing U+200B gives the original back.
_TAG_START = re.compile(r"<(?=[A-Za-z/!?])")


def keep_angle_text(s):
    return _TAG_START.sub("<\u200b", s)


def value(monday_type, v):
    if v is None or v == "" or v == [] or v is False:
        return None
    if monday_type == "numbers":
        return str(v)                                           # "123.5"
    if monday_type == "text":
        return keep_angle_text(str(v))                          # "Some text"
    if monday_type == "long_text":
        return {"text": keep_angle_text(str(v))}
    if monday_type == "status":
        return {"label": str(v)}
    if monday_type == "dropdown":
        labels = v if isinstance(v, (list, tuple)) else [v]
        if all(isinstance(x, int) for x in labels):              # tab 5 rev 9: write dropdowns by label ID
            return {"ids": labels}
        return {"labels": [str(x) for x in labels]}             # fallback when the label IDs were not read
    if monday_type == "date":
        return {"date": v.isoformat() if hasattr(v, "isoformat") else str(v)}
    if monday_type == "email":
        return {"email": str(v), "text": str(v)}
    if monday_type == "phone":
        return {"phone": str(v), "countryShortName": "US"}
    if monday_type == "checkbox":
        return {"checked": "true"}                              # only checked boxes are written
    if monday_type == "link":
        url, text = (v if isinstance(v, (list, tuple)) else (v, v))
        return {"url": str(url), "text": str(text)}
    if monday_type == "people":
        ids = v if isinstance(v, (list, tuple)) else [v]
        return {"personsAndTeams": [{"id": int(i), "kind": "person"} for i in ids]}
    if monday_type == "board_relation":
        ids = v if isinstance(v, (list, tuple)) else [v]
        return {"item_ids": [int(i) for i in ids]}              # only via change_multiple_column_values
    if monday_type in ("mirror", "formula", "name", "subtasks", None):
        raise ValueError(f"{monday_type!r} columns are never written as column values")
    raise ValueError(f"No value format for monday type {monday_type!r}")


def column_values(model_columns, row):
    """Build {column_id: value} for one staging row {Monday column name: value}.
    Only columns written by the load; blanks are left out."""
    out = {}
    for c in model_columns:
        if not c["written_by_load"] or c["monday_type"] in ("name", "subtasks", None):
            continue
        v = value(c["monday_type"], row.get(c["name"]))
        if v is None:
            continue
        if not c["column_id"]:
            raise RuntimeError(f"Column {c['name']!r} has no column_id in model.py (fill after Step 4)")
        out[c["column_id"]] = v
    return out
