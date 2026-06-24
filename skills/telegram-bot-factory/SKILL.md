---
name: telegram-bot-factory
description: "Use when Christian wants to create or modify a Telegram persona bot. Triggers on 'new telegram bot', 'add a bot', 'another persona bot', 'wire up a bot with Groq'. Scaffolds an end-to-end persona bot the way his existing 3 are built: BotFather token steps, persona system prompt, Groq wiring, launchd plist for autostart, and logging."
category: build
catalog_summary: "Scaffold a Groq + launchd Telegram persona bot"
---

# Telegram Bot Factory

Reproduces the pattern behind Christian's 3 existing bots (Business / Learning / General) so the next one takes minutes.

## Stack (match existing)
- Telegram Bot API token from BotFather.
- Groq for the LLM persona responses.
- Python bot script per persona.
- launchd `.plist` in `~/Library/LaunchAgents/` for autostart + keepalive.
- Log file per bot.

## Procedure
1. **Define persona:** name, purpose, tone, system prompt. Keep prompts short and specific.
2. **Token:** walk him through BotFather (`/newbot`, name, username ending in `bot`) and capture the token. Note: brand-new Telegram accounts have a cooldown before new bots.
3. **Script:** create the bot script following the existing bots' structure (reuse, don't reinvent — find the existing bot files first via the Claude Index / `~/Documents/Codes`). Wire the Groq key and persona prompt.
4. **Autostart:** write a launchd plist (Label, ProgramArguments → python + script, RunAtLoad, KeepAlive, StandardOut/Error log paths). `launchctl load` it.
5. **Logo (optional):** Claude-themed icon → BotFather `/setuserpic`.
6. **Verify:** send a test message, confirm a Groq-backed reply and that the log is writing.

## Guardrails
- Reuse the existing bots' code structure; locate them before writing new code.
- Keep the full-access Claude bridge locked to the authorized chat ID only.
- Don't commit tokens or the Groq key to git.
