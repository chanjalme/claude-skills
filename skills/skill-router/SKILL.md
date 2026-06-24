---
name: skill-router
description: "Use at the START of any non-trivial task to pick the right skills from Christian's large installed library before doing the work. Triggers when a task could plausibly match one or more installed skills, when the user says 'which skills', 'use the right skills', 'stack skills', or when starting building/design/research/business/job-hunt work. Routes to 2-4 relevant skills, orders them (process skill first, implementation second), and always ends the stack with an audit/review skill."
category: meta
catalog_summary: "Pick and stack the right skills for a task"
---

# Skill Router

Christian has 300+ skills installed. The failure mode is doing work raw when a skill exists, or picking the wrong one. This skill makes selection deliberate.

## When to run
At the start of any task that is not a one-line answer. Run BEFORE exploring or building.

## Procedure

1. **Classify the task** into one or more buckets:
   - Build / code (web, bot, game, script)
   - Design / brand / visual
   - Business / Luno (planning, marketing, finance, launch)
   - Job hunt (cover letter, LinkedIn, resume)
   - Research / learning / knowledge
   - Writing / content
   - Ops / debugging / review

2. **Pick 2-4 skills max.** Order them:
   - **Process skill first** — it sets HOW: `superpowers:brainstorming` (anything creative/new), `superpowers:systematic-debugging` (bugs), `superpowers:writing-plans` (multi-step), `superpowers:test-driven-development` (impl).
   - **Implementation/domain skill second** — `frontend-design`, `logo-creator`, `telegram-bot-factory`, `luno-os`, `deep-research`, `cover-letter-loop`, etc.
   - **Audit/review skill LAST, always** — `claude-design-auditor-skill`, `code-review`, `accessibility-audit`, `avoid-ai-writing`, `pm-skills:pm-critic`, or `verification-before-completion`. Never end a build without one.

3. **State the stack out loud** before starting: "Routing: [process] → [domain] → [audit]." One line. Then execute.

## Christian's standing preferences (from memory)
- Stack 2+ skills at once; always end with an audit/review skill to catch design flaws.
- For new builds: plan → explore → tests-first → minimum implementation, in that order.
- Personal skills to prefer when relevant: `luno-os`, `cover-letter-loop`, `vault-librarian`, `assumption-check`, `memory-hygiene`, `telegram-bot-factory`, `research-to-vault`.

## Anti-patterns
- Don't list every plausible skill. 2-4, ordered, then go.
- Don't skip the audit skill because the task "looks simple."
- Don't route for trivial conversational replies.
