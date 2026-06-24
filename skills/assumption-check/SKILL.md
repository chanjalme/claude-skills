---
name: assumption-check
description: "Use before starting any non-trivial or ambiguous task to surface hidden assumptions before doing work that a wrong guess would waste. Triggers when a request is multi-step, under-specified, or affects real files/business/shared state. Lists the assumptions being made and flags the riskiest one as a numbered yes/no question, matching Christian's clarifying-questions preference."
category: meta
catalog_summary: "Surface assumptions before non-trivial work"
---

# Assumption Check

Kills wrong-guess waste. Christian prefers scope-defining questions upfront, asked as numbered yes/no items.

## When to run
Before non-trivial work: builds, multi-file edits, business decisions, anything irreversible or affecting shared state. Skip for trivial lookups and clear one-liners.

## Procedure
1. **List assumptions** I'm about to act on (scope, inputs, target files/paths, format, definition of done). Keep to the 3-6 that actually matter.
2. **Flag the riskiest** one or two — the assumptions where being wrong costs the most rework.
3. **Ask as numbered yes/no** questions, only the risky ones, e.g.:
   1. You want this in the vault, not `~/Downloads`? (y/n)
   2. Output is a .docx, not markdown? (y/n)
4. If everything is low-risk and obvious, state the assumptions in one line and proceed without asking (per his "act on clear intent" rule).

## Rules
- Resolve "it / this / the file" to the most recent referent. Never ask which one.
- Only ask when a wrong guess would be destructive, irreversible, or affect shared state. Otherwise assume and proceed.
- Numbered, yes/no, scoped. No open-ended interrogation.
