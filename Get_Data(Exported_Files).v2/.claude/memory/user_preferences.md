# User preferences (how to work with this user)

- **Everything exactly as the Developer Guide says (user, 24 Nov).** No placeholders or "provisional" values, even in
  tests (e.g. Account IDs are always real 'A-' + 6 digits from C14, never 'A-TEST01'). When a full rule can't be
  applied yet, leave the column empty and say so; never invent a stand-in value.
- **Exactness over speed.** "Not to skip, not to create any misunderstanding." Follow the guide
  exactly; never invent values, labels or IDs. When unsure → ask / log, don't guess.
- **Folders stay independent.** Contacts / Pipeline / Students cleaning folders never share code;
  each Monday board has its own folder in Data_Migration.
- **Don't change things beyond what was asked.** Analyse first when asked to analyse; keep old
  files (move to `legacy/` instead of deleting unless deletion is explicitly requested).
- **Record everything.** Every change to data must be traceable (e.g. Stage 4 placeholder log with
  original + new value). Placeholders are currently FLAG-ONLY (`REMOVE_PLACEHOLDERS = False`).
- **Reports per stage**: `.csv` + `.md` per output folder; Dimensions report (rows/cols before/after,
  dropped columns/rows, required-columns check flagged FOUND / MISSING).
- **Imports**: new exports dropped in `Imported_Ontraport_Files/` are MOVED into the cleaning folders by
  Stage 1 (copy → verify → delete); otherwise the existing file is used.
- **Voice typing**: "Anthroport/Anthropic" = Ontraport; "context" = Contacts; "nodes" = notes.
- Data cleaning is a separate process — when working on migration, don't change cleaning unless asked.
- Monday internal automations (item moves between boards etc.) are out of scope.
- Keep `.claude/TASKS.md` updated so a new chat can continue.
