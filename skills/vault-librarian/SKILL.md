---
name: vault-librarian
description: "Use whenever creating, moving, or editing notes in Christian's Obsidian vault, or when the vault risks getting messy. Triggers on 'add a note', 'save this to the vault', 'where does this go', 'organize the vault', creating any new Claude-related folder or file. Enforces PARA placement, updates the Claude Index, backlinks new notes, and appends the activity log so the vault stays honest."
category: knowledge
catalog_summary: "PARA placement, backlinks, index + log upkeep"
---

# Vault Librarian

Keeps the Obsidian vault structured instead of accumulating orphan notes.

Vault root: `/Users/chanjalme/Documents/ClaudeProject/Obsedian/sample/smaple1` (typos `Obsedian`/`smaple1` are intentional — never rename).

## PARA placement rules
- `00 - Inbox` — quick captures, undecided.
- `10 - Projects` — active, time-bound work (Luno, specific builds).
- `20 - Areas` — ongoing responsibility (Business, Learning, Dev).
- `30 - Resources` — reference, templates, the Claude Index.
- `40 - Archive` — done/inactive.
- `50 - Zettelkasten` — atomic linked ideas.
- `Daily/` — `YYYY-MM-DD.md` from Daily Template.

Pick the most specific home. When unsure between Project and Area: time-bound → Project, evergreen → Area.

## On every note create/move
1. Place it in the right PARA folder using `obsidian_write_note`.
2. **Backlink:** add `[[...]]` links to related existing notes, and link the parent hub note back to it.
3. **Index:** if it's a Claude-related path, structural file, new folder, or new site, update `30 - Resources/Claude Index.md` so the locator stays accurate.
4. **Log:** append a one-line dated entry to the vault `Memory.md` activity log.

## Constraints
- Do not rename the typo'd folders. Do not move `~/sites/` repos or anything inside `~/.claude/` that the harness manages.
- New orphan files belong in `~/ClaudeArchive/`, not loose in home.
