"""Build the 5 Monday boards from the models and write every Monday ID back into model.py.

    python Data_Migration/tools/monday_setup.py check          # token works? (prints only OK + user name)
    python Data_Migration/tools/monday_setup.py plan           # what 'build' would create (no changes)
    python Data_Migration/tools/monday_setup.py build --yes    # create what is missing, then sync IDs
    python Data_Migration/tools/monday_setup.py sync           # read IDs from Monday → model.py (no creation)
    options: --fix-links  recreate link/mirror columns that point to a deleted/recreated board (with --yes)

Guide Steps 2–4: boards with exact names, columns in board order with type and labels (no LINK /
MIRROR / FORMULA first), then LINK (tab 5 K1–K6) → MIRROR → FORMULA, groups, then read every ID.
Nothing is created or deleted without --yes. If a board saved in model.py no longer exists in Monday
(deleted), 'build --yes' creates it again and replaces its IDs. Board / column names and labels come
only from model.py (generated from the guide) — never typed here.

Token: .env (MONDAY_API_TOKEN) via config.api_token(); it is never printed.
Not automated yet: saved views + hidden columns + column permissions (guide Step 4, B-tab 'VIEWS') —
see TASKS.md. Their IDs are synced if the views exist.
"""
import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import config                                    # noqa: E402
from core.monday_api import MondayAPI, MondayAPIError  # noqa: E402
from tools.build_models import update_ids        # noqa: E402
from tools.monday_ids import ensure_profile, list_profiles, save_snapshot  # noqa: E402

MODELS = [  # build order: plain boards first, subitems after the Leads board exists
    "Leads_Pipeline/model.py", "Student_Database/model.py", "Family_Database/model.py",
    "Test_Scores/model.py", "College_Planning/model.py", "Leads_Pipeline/model_subitems.py",
]
SUBITEMS = "Leads_Pipeline/model_subitems.py"
LEADS = "Leads_Pipeline/model.py"
# Guide tab 5 LINKS: (model, column, target model, column name on the target side for two-way pairs)
# CREATION ORDER matters for column order: Monday puts a reflection (the other side of a two-way link) at the END of
# its board and has no API to move a column. So links are created BEFORE every other column, in an order where each
# reflection is appended behind everything already there (checked against the guide column order):
#   Family DB: 'Students Database' (#9, K2 reflection) before 'Leads Pipeline' (#50, K1)  → K2 before K1
#   Student DB: 'Leads Student Row' #30 (K4) · 'Test Scores' #109 (K5) · 'College Planning' #122 (K6) → K4, K5, K6
#   Leads: 'Subitems (Students)' #144 then 'Family Database' #145 (K1 reflection) → Subitems column first, K1 last
# Every other column is then inserted with after_column_id = its guide predecessor.
LINKS = [
    ("Student_Database/model.py", "Family Database", "Family_Database/model.py", "Students Database"),  # K2
    ("Student_Database/model.py", "Leads Pipeline", LEADS, None),                             # K3 one-way
    # K4 (tab 5, rev 9): created at SUBITEM level and written from the subitem side; other side 'Leads Student Row'
    (SUBITEMS, "Student Database", "Student_Database/model.py", "Leads Student Row"),         # K4
    ("Test_Scores/model.py", "Student", "Student_Database/model.py", "Test Scores"),          # K5
    ("College_Planning/model.py", "Student", "Student_Database/model.py", "College Planning"),  # K6
    ("Family_Database/model.py", "Leads Pipeline", LEADS, "Family Database"),                 # K1
]
WORKSPACE_FILE = config.MIGRATION_DIR / "monday_workspace.json"     # not secret: workspace id per environment
PLAIN_TYPES = {"text", "long_text", "numbers", "date", "email", "phone", "checkbox", "link", "people", "file"}


class Enum(str):
    """A GraphQL enum value (written without quotes)."""


def gql(v):
    """Python value → GraphQL input literal."""
    if isinstance(v, Enum):
        return str(v)
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, str):
        return json.dumps(v, ensure_ascii=False)
    if isinstance(v, (list, tuple)):
        return "[" + ", ".join(gql(x) for x in v) + "]"
    if isinstance(v, dict):
        return "{" + ", ".join(f"{k}: {gql(x)}" for k, x in v.items()) + "}"
    raise TypeError(type(v))


def load_model(rel):
    spec = importlib.util.spec_from_file_location(rel.replace("/", "_"), config.MIGRATION_DIR / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class Setup:
    def __init__(self, yes=False, fix_links=False, offline=False):
        self.yes, self.fix_links, self.offline = yes, fix_links, offline
        self.api = None if offline else MondayAPI(dry_run=False)
        self.models = {rel: load_model(rel) for rel in MODELS}
        self.board_ids = {}          # rel → board id (current run)
        self.recreated = set()       # rels whose board was (re)created this run
        self.actions = []            # plan / done log
        self._colors = None

    # ── helpers ─────────────────────────────────────────────────────────────
    def q(self, gql_text):
        return self.api.query(gql_text)

    def act(self, text, fn=None):
        """Record an action; run it only with --yes."""
        self.actions.append(("DO" if self.yes else "PLAN") + "  " + text)
        print(self.actions[-1])
        return fn() if (self.yes and fn) else None

    def board_state(self, board_id):
        """{'columns': {title: {id,type,settings}}, 'groups': {title: id}, 'views': {name: id}} or None if gone."""
        if not board_id:
            return None
        base = (f"query {{ boards(ids: [{int(board_id)}]) {{ id name state "
                f"columns {{ id title type settings description }} groups {{ id title }}")
        try:
            data = self.q(base + " views { id name } } }")
        except MondayAPIError:                       # 'views' not available → read without it
            data = self.q(base + " } }")
        boards = data.get("boards") or []
        if not boards or boards[0].get("state") in ("deleted", "archived"):
            return None
        b = boards[0]
        return {"name": b["name"],
                "columns": {c["title"]: c for c in b["columns"]},
                "groups": {g["title"]: g["id"] for g in b["groups"]},
                "views": {v["name"]: v["id"] for v in (b.get("views") or [])}}

    def find_board_by_name(self, ws_id, name):
        page = 1
        while True:
            data = self.q(f"query {{ boards(workspace_ids: [{ws_id}], limit: 100, page: {page}) {{ id name state }} }}")
            boards = data.get("boards") or []
            for b in boards:
                if b["name"] == name and b.get("state") == "active":
                    return int(b["id"])
            if len(boards) < 100:
                return None
            page += 1

    def status_colors(self):
        if self._colors is None:
            data = self.q('query { __type(name: "StatusColumnColors") { enumValues { name } } }')
            self._colors = [e["name"] for e in ((data.get("__type") or {}).get("enumValues") or [])]
            if not self._colors:
                raise MondayAPIError("Could not read StatusColumnColors from the API — cannot create status labels.")
        return self._colors

    # ── workspace ───────────────────────────────────────────────────────────
    def workspace(self):
        ws = config.workspace_id()
        saved = json.loads(WORKSPACE_FILE.read_text(encoding="utf-8")) if WORKSPACE_FILE.exists() else {}
        ws = ws or saved.get(config.ENVIRONMENT)
        if ws:
            data = self.q(f"query {{ workspaces(ids: [{int(ws)}]) {{ id name }} }}")
            if data.get("workspaces"):
                print(f"Workspace: {data['workspaces'][0]['name']} ({ws})")
                return int(ws)
            print(f"Workspace {ws} not found in Monday.")
        name = config.WORKSPACE_NAME.get(config.ENVIRONMENT)
        if not name:
            raise SystemExit("No LIVE workspace name — ask Bilal and set config.WORKSPACE_NAME['LIVE'].")

        def create():
            d = self.q(f"mutation {{ create_workspace(name: {gql(name)}, kind: {Enum('closed')}, "
                       f"description: {gql('Ontraport migration (' + config.ENVIRONMENT + ')')}) {{ id }} }}")
            new_id = int(d["create_workspace"]["id"])
            saved[config.ENVIRONMENT] = new_id
            WORKSPACE_FILE.write_text(json.dumps(saved, indent=2), encoding="utf-8")
            return new_id
        return self.act(f"create private (closed) workspace {name!r}", create)

    # ── boards ──────────────────────────────────────────────────────────────
    def ensure_board(self, rel, ws_id):
        m = self.models[rel]
        if rel == SUBITEMS:
            return self.ensure_subitems_board()
        name = m.BOARD["name"]
        bid = m.BOARD["board_id"]
        state = self.board_state(bid) if bid else None
        if bid and not state:
            print(f"! {name}: saved board {bid} no longer exists in Monday.")
        if not state and ws_id:
            found = self.find_board_by_name(ws_id, name)
            if found:
                bid, state = found, self.board_state(found)
                print(f"{name}: found by name ({bid}).")
        if state:
            self.board_ids[rel] = int(bid)
            return state

        def create():
            d = self.q(f"mutation {{ create_board(board_name: {gql(name)}, board_kind: {Enum('private')}, "
                       f"workspace_id: {int(ws_id)}, empty: true) {{ id }} }}")
            new_id = int(d["create_board"]["id"])
            update_ids(rel, board_id=new_id, clear=True)        # old IDs are invalid now
            self.models[rel] = load_model(rel)
            return new_id
        new_id = self.act(f"create board {name!r}", create)
        if new_id:
            self.board_ids[rel] = new_id
            self.recreated.add(rel)
            return self.board_state(new_id)
        return {"columns": {}, "groups": {}, "views": {}}

    def ensure_subitems_board(self):
        leads = self.models[LEADS]
        col = next(c for c in leads.COLUMNS if c["monday_type"] == "subtasks")
        lid = self.board_ids.get(LEADS) or leads.BOARD["board_id"]
        if LEADS in self.recreated and SUBITEMS not in self.recreated:
            self.recreated.add(SUBITEMS)                  # new Leads board → new subitems board
            if self.yes:
                update_ids(SUBITEMS, clear=True)
                self.models[SUBITEMS] = load_model(SUBITEMS)
        state = self.board_state(lid) if lid else None
        sub_col = (state or {}).get("columns", {}).get(col["name"])
        if not sub_col:
            return {"columns": {}, "groups": {}, "views": {}}
        settings = sub_col.get("settings") or {}
        if isinstance(settings, str):
            settings = json.loads(settings or "{}")
        ids = settings.get("boardIds") or []
        if not ids:
            print("! Subitems board id not found in the 'Subitems (Students)' column settings. "
                  "Add one subitem by hand on any Leads item (then delete it) and run again.")
            return {"columns": {}, "groups": {}, "views": {}}
        self.board_ids[SUBITEMS] = int(ids[0])
        sub_model = self.models[SUBITEMS]
        if not sub_model.BOARD["board_id"] and not any(c["column_id"] for c in sub_model.COLUMNS):
            self.recreated.add(SUBITEMS)        # brand-new subitems board → remove Monday's default columns
        return self.board_state(ids[0]) or {"columns": {}, "groups": {}, "views": {}}

    # ── column position (guide order) ───────────────────────────────────────
    def after_id(self, rel, col_name, existing):
        """ID of the nearest column BEFORE col_name (guide order) that already exists on the board; else the item
        name column. Every column is inserted right behind it, so the board ends up in exact guide order."""
        names = [c["name"] for c in self.models[rel].COLUMNS if c["monday_type"]]
        for prev in reversed(names[:names.index(col_name)]):
            if prev in existing and existing[prev]["type"] != "name":
                return existing[prev]["id"]
        return "name"

    @staticmethod
    def desc_arg(c):
        return f", description: {gql(c['description'])}" if c.get("description") else ""

    # ── columns ─────────────────────────────────────────────────────────────
    def create_plain_column(self, bid, c, labels_plan, after="name"):
        t = c["monday_type"]
        title = c["name"]
        pos = f", after_column_id: {gql(after)}" + self.desc_arg(c)
        if t == "status":
            labels = labels_plan.get(title, {}).get("labels") or c["labels"]
            colors = self.status_colors()
            if len(labels) > min(40, len(colors)):
                raise MondayAPIError(f"{title!r}: {len(labels)} status labels — over the limit.")
            # Step 2: Monday's default colours in label order (no colour has a meaning)
            defaults = {"labels": [{"color": Enum(colors[i]), "label": lab, "index": i}
                                   for i, lab in enumerate(labels)]}
            return f"create_status_column(board_id: {bid}, title: {gql(title)}, defaults: {gql(defaults)}{pos}) {{ id }}"
        if t == "dropdown":
            labels = labels_plan.get(title, {}).get("labels") or c["labels"]
            defaults = {"labels": [{"label": lab} for lab in labels]}
            if "One choice" in c["settings"]:
                defaults.update({"limit_select": True, "label_limit_count": 1})
            return f"create_dropdown_column(board_id: {bid}, title: {gql(title)}, defaults: {gql(defaults)}{pos}) {{ id }}"
        if t in PLAIN_TYPES:
            return f"create_column(board_id: {bid}, title: {gql(title)}, column_type: {Enum(t)}{pos}) {{ id }}"
        raise ValueError(f"not a plain column: {title} ({t})")

    def ensure_name_column(self, rel, state):
        m, bid = self.models[rel], self.board_ids.get(rel)
        name_col = next(c for c in m.COLUMNS if c["monday_type"] == "name")
        current_name = next((t for t, x in state["columns"].items() if x["type"] == "name"), None)
        if bid and current_name != name_col["name"]:
            self.act(f"{m.BOARD['name']}: rename item name column → {name_col['name']!r}",
                     lambda: self.q(f'mutation {{ change_column_title(board_id: {bid}, column_id: "name", '
                                    f'title: {gql(name_col["name"])}) {{ id }} }}'))

    def ensure_subitems_column_first(self, rel, state):
        """Leads only: the 'Subitems (Students)' column is created BEFORE the links (Monday appends it at the end and
        it can't be moved; K1's reflection 'Family Database' must come right after it)."""
        m, bid = self.models[rel], self.board_ids.get(rel)
        for c in m.COLUMNS:
            if c["monday_type"] == "subtasks" and c["name"] not in state["columns"]:
                self.act(f"{m.BOARD['name']}: create subitems column {c['name']!r} (via a temporary item + subitem, "
                         f"deleted afterwards — the API can't create 'subtasks' columns)",
                         (lambda c=c: self.create_subitems_column(bid, c["name"])) if bid else None)

    def ensure_plain_columns(self, rel, labels_plan):
        m, bid = self.models[rel], self.board_ids.get(rel)
        existing = self.board_state(bid)["columns"] if bid else {}
        for c in m.COLUMNS:
            t = c["monday_type"]
            if t in (None, "name", "mirror", "formula", "board_relation", "subtasks") or c["name"] in existing:
                continue
            after = self.after_id(rel, c["name"], existing)

            def create(c=c, after=after, existing=existing):
                d = self.q("mutation { " + self.create_plain_column(bid, c, labels_plan, after) + " }")
                new_id = next(iter(d.values()))["id"]
                existing[c["name"]] = {"id": new_id, "type": c["monday_type"], "title": c["name"]}
            self.act(f"{m.BOARD['name']}: create {t} column {c['name']!r}"
                     + (f" ({len(labels_plan.get(c['name'], {}).get('labels', c['labels']))} labels)"
                        if t in ("status", "dropdown") else "")
                     + (" + description" if c.get("description") else ""),
                     create if bid else None)

    def ensure_descriptions(self, rel):
        """Columns that already existed (or were created without one): set the guide description (Step 2)."""
        m, bid = self.models[rel], self.board_ids.get(rel)
        if not bid:
            return
        cols = self.board_state(bid)["columns"]
        for c in m.COLUMNS:
            want = c.get("description") or ""
            have = (cols.get(c["name"]) or {}).get("description") or ""
            if want and c["name"] in cols and have != want:
                self.act(f"{m.BOARD['name']}: set description of {c['name']!r}",
                         lambda c=c, cid=cols[c["name"]]["id"], want=want: self.q(
                             f"mutation {{ change_column_metadata(board_id: {bid}, column_id: {gql(cid)}, "
                             f"column_property: {Enum('description')}, value: {gql(want)}) {{ id }} }}"))

    def create_subitems_column(self, bid, title):
        """Monday creates the subitems column + subitems board with the first subitem. Create a temporary item and
        subitem, then delete the item (its subitem goes with it) and rename the subitems column to the guide name."""
        item = self.q(f'mutation {{ create_item(board_id: {bid}, item_name: "__setup_temp__") {{ id }} }}')
        item_id = item["create_item"]["id"]
        try:
            self.q(f'mutation {{ create_subitem(parent_item_id: {item_id}, item_name: "__setup_temp__") '
                   f'{{ id board {{ id }} }} }}')
        finally:
            self.q(f"mutation {{ delete_item(item_id: {item_id}) {{ id }} }}")
        cols = self.board_state(bid)["columns"]
        sub = next((x for x in cols.values() if x["type"] == "subtasks"), None)
        if not sub:
            raise MondayAPIError("Subitems column did not appear after creating a subitem.")
        if sub["title"] != title:
            self.q(f"mutation {{ change_column_title(board_id: {bid}, column_id: {gql(sub['id'])}, "
                   f"title: {gql(title)}) {{ id }} }}")

    def remove_defaults(self, rel):
        """Freshly created boards only: delete Monday's default columns / groups not in the guide."""
        if rel not in self.recreated or not self.yes:
            return
        m, bid = self.models[rel], self.board_ids[rel]
        state = self.board_state(bid)
        wanted = {c["name"] for c in m.COLUMNS}
        for title, col in state["columns"].items():
            if col["type"] != "name" and title not in wanted:
                self.act(f"{m.BOARD['name']}: delete default column {title!r}",
                         lambda col=col: self.q(f'mutation {{ delete_column(board_id: {bid}, column_id: '
                                                f'{gql(col["id"])}) {{ id }} }}'))

    def ensure_groups(self, rel):
        m, bid = self.models[rel], self.board_ids.get(rel)
        groups = list(m.BOARD["groups"])
        if not groups or not bid:
            for g in groups:
                self.act(f"{m.BOARD['name']}: create group {g!r}")
            return
        state = self.board_state(bid)
        for g in groups:                                        # create in guide order (each at the bottom)
            if g not in state["groups"]:
                self.act(f"{m.BOARD['name']}: create group {g!r}",
                         lambda g=g: self.q(f"mutation {{ create_group(board_id: {bid}, group_name: {gql(g)}, "
                                            f"position_relative_method: {Enum('after_at')}, "
                                            f"relative_to: {gql(self._last_group(bid))}) {{ id }} }}")
                         if self._last_group(bid) else
                         self.q(f"mutation {{ create_group(board_id: {bid}, group_name: {gql(g)}) {{ id }} }}"))
        if rel in self.recreated and self.yes:
            state = self.board_state(bid)
            for title, gid in state["groups"].items():
                if title not in groups:
                    self.act(f"{m.BOARD['name']}: delete default (empty) group {title!r}",
                             lambda gid=gid: self.q(f"mutation {{ delete_group(board_id: {bid}, group_id: "
                                                    f"{gql(gid)}) {{ id }} }}"))

    def _last_group(self, bid):
        data = self.q(f"query {{ boards(ids: [{bid}]) {{ groups {{ id position }} }} }}")
        groups = (data.get("boards") or [{}])[0].get("groups") or []
        return max(groups, key=lambda g: float(g["position"]))["id"] if groups else None

    # ── links / mirrors / formulas (guide Step 3) ───────────────────────────
    def ensure_links(self):
        for rel, col_name, target, other_name in LINKS:
            bid, tid = self.board_ids.get(rel), self.board_ids.get(target)
            state = self.board_state(bid) if bid else {"columns": {}}
            col = state["columns"].get(col_name)
            stale = col and tid and str(tid) not in json.dumps(col.get("settings") or {})
            if col and not stale:
                continue
            board = self.models[rel].BOARD["name"]
            if stale:
                if not self.fix_links:
                    print(f"! {board} '{col_name}' points to an old board — run build --yes --fix-links to recreate it.")
                    continue
                self.act(f"{board}: delete stale link column {col_name!r}",
                         lambda bid=bid, col=col: self.q(f"mutation {{ delete_column(board_id: {bid}, column_id: "
                                                         f"{gql(col['id'])}) {{ id }} }}"))
            two_way = other_name is not None
            if not (bid and tid):
                self.act(f"{board}: create link column {col_name!r} → {self.models[target].BOARD['name']}"
                         + (f" (two-way, other side {other_name!r})" if two_way else " (one-way)"))
                continue
            after = self.after_id(rel, col_name, state["columns"])
            link_col = self.models[rel].column(col_name)
            defaults = json.dumps({"boardIds": [tid], "allowMultipleItems": True,
                                   "allowCreateReflectionColumn": two_way})

            def create(bid=bid, tid=tid, col_name=col_name, other_name=other_name, defaults=defaults, after=after,
                       link_col=link_col):
                before = set(self.board_state(tid)["columns"]) if other_name else set()
                self.q(f"mutation {{ create_column(board_id: {bid}, title: {gql(col_name)}, column_type: "
                       f"{Enum('board_relation')}, defaults: {gql(defaults)}, after_column_id: {gql(after)}"
                       + self.desc_arg(link_col) + ") { id } }")
                if other_name:                                   # rename the reflection column (tab 5)
                    after_state = self.board_state(tid)["columns"]
                    new = [t for t, x in after_state.items() if t not in before and x["type"] == "board_relation"]
                    if new:
                        self.q(f"mutation {{ change_column_title(board_id: {tid}, column_id: "
                               f"{gql(after_state[new[0]]['id'])}, title: {gql(other_name)}) {{ id }} }}")
                    else:
                        print(f"! No reflection column appeared on the target board for {col_name!r}; "
                              f"create {other_name!r} there by hand as the other end of this connection.")
            self.act(f"{board}: create link column {col_name!r} → {self.models[target].BOARD['name']}"
                     + (f" (two-way; other side renamed {other_name!r})" if two_way else " (one-way)"), create)

    def _prev_column_id(self, rel, col_name):
        m, bid = self.models[rel], self.board_ids.get(rel)
        cols = self.board_state(bid)["columns"] if bid else {}
        names = [c["name"] for c in m.COLUMNS]
        for prev in reversed(names[:names.index(col_name)]):
            if prev in cols:
                return cols[prev]["id"]
        return None

    def ensure_mirrors_and_formulas(self):
        link_target = {(rel, col): target for rel, col, target, _ in LINKS}
        for rel, other_rel, other_col, _ in [(t, r, o, None) for r, c, t, o in LINKS if o]:
            link_target[(rel, other_col)] = other_rel          # reflection side of two-way links
        for rel in MODELS:
            m, bid = self.models[rel], self.board_ids.get(rel)
            cols = self.board_state(bid)["columns"] if bid else {}
            for c in m.COLUMNS:
                if c["monday_type"] not in ("mirror", "formula") or c["name"] in cols:
                    continue
                label = f"{m.BOARD['name']}: create {c['monday_type']} column {c['name']!r}"
                if not bid:
                    self.act(label)
                    continue
                if c["monday_type"] == "mirror":
                    mt = re.search(r"through '(.+?)' show '(.+?)'", c["settings"])
                    if not mt:
                        print(f"! Cannot read mirror settings for {c['name']!r}: {c['settings']!r}")
                        continue
                    through, show = mt.group(1), mt.group(2)
                    target = link_target.get((rel, through))
                    tid = self.board_ids.get(target)
                    tcols = self.board_state(tid)["columns"] if tid else {}
                    if through not in cols or show not in tcols:
                        print(f"! {label}: link {through!r} or source column {show!r} missing — run again after links exist.")
                        continue
                    defaults = {"settings": {"relation_column": {cols[through]["id"]: True},
                                             "displayed_linked_columns": [{"board_id": str(tid),
                                                                           "column_ids": [tcols[show]["id"]]}]}}
                else:
                    ft = re.search(r"Formula:\s*(.+?)\s*(?:Column description \(exactly\):.*)?$", c["settings"], re.S)
                    if not ft:
                        print(f"! Cannot read formula for {c['name']!r}")
                        continue
                    expr, missing = ft.group(1).strip(), []

                    def to_id(mm, cols=cols, missing=missing):
                        name = mm.group(1)
                        if name in cols:
                            return "{" + cols[name]["id"] + "}"
                        missing.append(name)
                        return mm.group(0)
                    expr = re.sub(r"\{([^{}]+)\}", to_id, expr)
                    if missing:
                        print(f"! {label}: columns not found for formula: {missing}")
                        continue
                    defaults = {"settings": {"formula": expr}}
                after = self.after_id(rel, c["name"], cols)

                def create_mf(bid=bid, c=c, defaults=defaults, after=after, cols=cols):
                    d = self.q(f"mutation {{ create_column(board_id: {bid}, title: {gql(c['name'])}, column_type: "
                               f"{Enum(c['monday_type'])}, defaults: {gql(json.dumps(defaults))}, "
                               f"after_column_id: {gql(after)}" + self.desc_arg(c) + ") { id } }")
                    cols[c["name"]] = {"id": d["create_column"]["id"], "type": c["monday_type"], "title": c["name"]}
                self.act(label + (" + description" if c.get("description") else ""), create_mf)

    # ── rebuild: archive the current boards (recoverable in Monday's archive), clear their IDs ───────────────
    def archive_boards(self, ws_id):
        """Archive (never delete) every board of the models — by saved ID and by exact name in this workspace — so
        'build' creates them fresh in exact guide order. Archived boards and their items can be restored in Monday."""
        seen = set()
        for rel in MODELS:
            if rel == SUBITEMS:
                continue                                   # the subitems board goes with its Leads board
            m = self.models[rel]
            ids = {int(m.BOARD["board_id"])} if m.BOARD.get("board_id") else set()
            found = self.find_board_by_name(ws_id, m.BOARD["name"]) if ws_id else None
            if found:
                ids.add(found)
            for bid in sorted(ids - seen):
                seen.add(bid)
                if self.board_state(bid) is None:
                    continue
                self.act(f"archive board {m.BOARD['name']!r} ({bid})",
                         lambda bid=bid: self.q(f"mutation {{ archive_board(board_id: {bid}) {{ id }} }}"))
        if self.yes:
            for rel in MODELS:
                update_ids(rel, clear=True)
        self.recreated.clear()
        self.board_ids.clear()

    # ── sync IDs → model.py (guide Step 4) ──────────────────────────────────
    def sync(self):
        for rel in MODELS:
            m = self.models[rel]
            bid = self.board_ids.get(rel) or m.BOARD["board_id"]
            if rel == SUBITEMS and not bid:
                self.ensure_subitems_board()
                bid = self.board_ids.get(SUBITEMS)
            state = self.board_state(bid) if bid else None
            if not state:
                print(f"- {m.BOARD['name']}: not in Monday — IDs not synced.")
                continue
            cols = {c["name"]: state["columns"][c["name"]]["id"] for c in m.COLUMNS
                    if c["name"] in state["columns"]}
            groups = {g: state["groups"][g] for g in m.BOARD["groups"] if g in state["groups"]}
            views = {v["name"]: state["views"][v["name"]] for v in m.BOARD["views"] if v["name"] in state["views"]}
            update_ids(rel, board_id=int(bid), groups=groups, views=views, columns=cols)
            self.models[rel] = load_model(rel)
            missing = [c["name"] for c in m.COLUMNS if c["monday_type"] and c["name"] not in state["columns"]]
            extra = [t for t, x in state["columns"].items()
                     if t not in {c["name"] for c in m.COLUMNS} and x["type"] != "name"]
            print(f"✓ {m.BOARD['name']} ({bid}): {len(cols)} column IDs, {len(groups)} groups, {len(views)} views"
                  + (f" | missing in Monday: {missing}" if missing else "")
                  + (f" | extra in Monday (not in guide): {extra}" if extra else ""))


def labels_plan_all(models):
    from core.labels import plan_labels
    from core.readers import read_all
    data = read_all()
    plan = {rel: plan_labels(m.COLUMNS, data) for rel, m in models.items()}
    out = config.OUTPUT_DIR / "label_plan.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    import csv
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["model", "column", "n_labels", "labels", "added_from_export", "note"])
        for rel, p in plan.items():
            for col, x in p.items():
                w.writerow([rel, col, len(x["labels"]), " | ".join(x["labels"]), " | ".join(x["added"]), x["note"]])
    print(f"Label plan written to {out} (review the labels added from the export).")
    return plan


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["check", "plan", "build", "rebuild", "sync", "profiles"])
    ap.add_argument("--yes", action="store_true", help="really create / delete in Monday")
    ap.add_argument("--fix-links", action="store_true", help="recreate link columns that point to an old board")
    a = ap.parse_args()

    if a.command == "check":
        data = MondayAPI(dry_run=False).query("query { me { name account { id name } } }")
        print(f"OK — token works (user: {data['me']['name']}, account: {data['me']['account']['name']} "
              f"/ {data['me']['account']['id']}).")
        return
    if a.command == "profiles":
        list_profiles()
        return

    offline = False
    if a.command == "plan":
        try:
            config.api_token()
        except RuntimeError:
            offline = True
            print("(no token in .env — offline plan: everything would be created)\n")
    s = Setup(yes=(a.command in ("build", "rebuild") and a.yes), fix_links=a.fix_links, offline=offline)
    if a.command in ("build", "rebuild") and not a.yes:
        print(f"Nothing changed. Run '{a.command} --yes' to change Monday (or 'plan' to preview).")
        return

    profile = account = ws = None
    if not offline:
        ws = s.workspace()                                  # (plan: never creates)
        if ws:                                              # IDs per account + workspace
            profile, account = ensure_profile(s.api, ws)
            s.models = {rel: load_model(rel) for rel in MODELS}

    if a.command == "sync":
        s.sync()
        if profile:
            save_snapshot(profile, account, ws)
            print(f"IDs saved for profile {profile}.")
        return

    plan = labels_plan_all(s.models)
    if offline:
        for rel in MODELS:
            m = s.models[rel]
            print(f"\n{m.BOARD['name']}: create board · {len(m.BOARD['groups'])} groups · "
                  f"{sum(1 for c in m.COLUMNS if c['monday_type'] not in (None, 'name', 'mirror', 'formula', 'board_relation'))} plain columns · "
                  f"{sum(1 for c in m.COLUMNS if c['monday_type'] == 'board_relation')} links · "
                  f"{sum(1 for c in m.COLUMNS if c['monday_type'] == 'mirror')} mirrors · "
                  f"{sum(1 for c in m.COLUMNS if c['monday_type'] == 'formula')} formulas")
        return

    if not ws:                                              # build --yes created the workspace just now
        ws = s.workspace()
        if ws:
            profile, account = ensure_profile(s.api, ws)
            s.models = {rel: load_model(rel) for rel in MODELS}
    if a.command == "rebuild":                              # guide changed the column order → fresh boards
        s.archive_boards(ws)
        s.models = {rel: load_model(rel) for rel in MODELS}
    # Order matters (see LINKS): boards + item-name titles + the Leads Subitems column, then the links, then every
    # other column inserted behind its guide predecessor, then mirrors / formulas, groups, descriptions.
    for rel in MODELS:                                      # Step 2: boards (subitems board comes from Leads)
        state = s.ensure_board(rel, ws)
        if s.board_ids.get(rel):
            s.remove_defaults(rel)
            state = s.board_state(s.board_ids[rel])
            s.ensure_name_column(rel, state)
        if rel == LEADS:
            s.ensure_subitems_column_first(rel, state)
    s.ensure_links()                                        # Step 3: LINK columns (K2, K3, K4, K5, K6, K1)
    for rel in MODELS:                                      # Step 2: plain columns in guide order
        s.ensure_plain_columns(rel, plan[rel])
    s.ensure_mirrors_and_formulas()                         # Step 3: MIRROR + FORMULA
    for rel in MODELS:                                      # Step 4: groups; Step 2: column descriptions
        s.ensure_groups(rel)
        s.ensure_descriptions(rel)
    if s.yes:
        s.sync()
        if profile:
            save_snapshot(profile, account, ws)
            print(f"IDs saved for profile {profile}.")
    print(f"\n{len(s.actions)} action(s) {'done' if s.yes else 'planned'}.")


if __name__ == "__main__":
    try:
        main()
    except (MondayAPIError, RuntimeError) as e:
        print(f"ERROR: {e}")
        sys.exit(1)
