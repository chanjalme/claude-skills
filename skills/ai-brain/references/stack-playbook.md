# AI Brain: Christian's Stack Playbook

Practical wiring for the AI Christian actually builds. macOS, UTC+8, Python, solo operator.

## Provider routing: Groq vs Claude
Two providers cover almost everything he builds.

- **Groq** - extremely fast inference of open models (Llama, Qwen, etc.), low cost, generous free tier. Use for: the Telegram persona bots, high-volume simple chat, classification, routing, anything latency-sensitive where frontier reasoning isn't required.
- **Claude** - best quality, agentic tool use, long context, reliable structured output. Use for: hard reasoning, multi-step agents, code, document analysis, anything where being right matters more than being instant. Read `claude-api` for current model IDs, pricing, and params.

**Default routing pattern:** Groq/small model for the high-volume easy path; escalate to Claude (or a bigger model) only for the hard cases. A cheap classifier deciding "easy vs hard" up front pays for itself.

## The persona-bot pattern (reuse `telegram-bot-factory`)
His 3 bots already follow this. For a new AI bot:
- Python script, Groq client, short specific system prompt per persona.
- Keep conversation memory bounded: last N turns + a rolling summary (compaction), not the whole history.
- launchd plist in `~/Library/LaunchAgents/` with RunAtLoad + KeepAlive + log paths.
- Lock any full-access/admin bridge to the authorized chat ID only.

## Keys and secrets
- Never commit keys. Use a `.env` (gitignored) loaded with `python-dotenv`, or macOS Keychain via `security` for stronger storage.
- One key per provider in env vars (`GROQ_API_KEY`, `ANTHROPIC_API_KEY`). Reference by name in code.
- Don't paste keys into prompts, logs, or the vault.

## Local memory + RAG (small scale)
He doesn't need cloud vector infra for personal/business tools.
- **Tiny corpus (under ~10k chunks):** embed with an API or a local model, store vectors in SQLite or a NumPy file, cosine search in memory. Simple and fast.
- **Growing/structured:** `pgvector` on a local Postgres, or Chroma for a local persistent store.
- **The Obsidian vault is already a knowledge base.** For "answer from my notes" tools: chunk the vault markdown, embed, index, retrieve, cite the note path. Route new saved facts through `memory-hygiene`; file research through `research-to-vault`.

## Cost and latency control
- **Prompt caching** on the static system prompt + reference blocks (Claude). Big win for agents and RAG.
- **Cap `max_tokens`** and agent step counts. Runaway loops are the main surprise bill.
- **Route by difficulty** (above). Most traffic should hit the cheap model.
- **Batch** offline jobs (embedding, bulk classification). **Stream** chat responses so it feels instant even when total latency is similar.
- **Log tokens per call** so cost is visible, not a month-end surprise.

## Deployment on macOS
- Long-running agents/bots: launchd (autostart, keepalive, logging). Reuse the bot-factory plist pattern.
- Scheduled AI jobs (daily summary, digest): launchd `StartCalendarInterval`, or a `/schedule` cloud agent for things that should run when the Mac is off.
- One-off or interactive AI tools: plain Python scripts in `~/Documents/Codes`, logged in the Claude Index.

## Where each existing skill plugs in
- `telegram-bot-factory` - ship a Groq bot.
- `mcp-builder` - expose tools/data to Claude as reusable MCP servers.
- `memory-hygiene` + `research-to-vault` - long-term memory and knowledge persistence.
- `fullstack-dev-skills:rag-architect` / `prompt-engineer` / `fine-tuning-expert` - deep specialist passes when a stage gets hard.
- `claude-api` - always, for Claude model facts.
