---
name: memory-hygiene
description: "Use when deciding what to remember and where to store it, to keep Christian's two memory systems clean and non-overlapping. Triggers on 'remember this', 'save this for later', end-of-session handoffs, or when a durable fact emerges. Decides Obsidian vault vs ~/.claude auto-memory vs ~/.remember buffer, dedups against existing memories, and writes in the correct format."
category: meta
catalog_summary: "Decide what to save and where; dedup; format"
---

# Memory Hygiene

Christian has three memory stores that drift and overlap. This routes each fact to exactly one home.

## The three stores
1. **Obsidian vault `Memory.md`** — the human-facing source of truth and activity log. Personal/business narrative, project state, decisions.
2. **`~/.claude/projects/-Users-chanjalme/memory/` (auto-memory)** — facts that should load into EVERY Claude session: preferences, identity, references, recurring feedback. One fact per file + a one-line pointer in `MEMORY.md`.
3. **`~/.remember/` buffer** — short-term session history (now/today/recent). Ephemeral, rolls up automatically. Do not hand-curate.

## Routing rules
- Cross-session preference / how-I-should-work / identity / reference URL → **auto-memory** file (type: user/feedback/project/reference).
- Project/business narrative, decisions, plans → **vault** (via vault-librarian).
- "What we did this session" → leave it to **`.remember`**, don't duplicate into auto-memory.

## Before saving (always)
1. **Dedup:** search the target store for an existing memory on this topic. Update it instead of creating a duplicate. Delete memories that turn out wrong.
2. **Worth it?** Skip anything derivable from the repo, code, or git history. If asked to remember something obvious, save the non-obvious *why* instead.
3. **Format:** auto-memory needs frontmatter (name, description, metadata.type) + a one-line `MEMORY.md` pointer. Convert relative dates to absolute (UTC+8).

## Anti-patterns
- Don't write the same fact into two stores.
- Don't put session-only detail into auto-memory.
- Don't bloat `MEMORY.md` with content — one pointer line only.
