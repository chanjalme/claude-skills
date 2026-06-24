# AI Brain: Architecture

How to design the brain of an AI system. Read when building agents, RAG, memory, or multi-component AI apps.

## The 5 building blocks
Every AI brain is some arrangement of these. Name which ones you need before writing code.

1. **Model** - the reasoning engine. Choose by task difficulty, not habit (see training-models).
2. **Context** - everything in the prompt at inference time: instructions, retrieved docs, history, tool results. The real lever.
3. **Memory** - what persists across turns/sessions beyond the context window.
4. **Tools** - functions the model can call to act or fetch (search, code exec, APIs, DB).
5. **Control loop** - what decides the next step: a fixed workflow, or the model itself (agent).

## Workflows vs agents
Anthropic's distinction, and it matters for cost and reliability.

- **Workflow:** you orchestrate the steps in code. Predictable, cheap, debuggable. Use whenever the path is known.
- **Agent:** the model runs in a loop, choosing tools and steps until done. Flexible, but costs more and compounds errors. Use only when the path can't be predefined.

Default to workflows. Reach for an agent when the task genuinely needs open-ended tool use and dynamic decisions.

### Workflow patterns (compose these)
- **Prompt chaining** - output of step N feeds step N+1. Break a hard task into checkable stages.
- **Routing** - a classifier sends input to the right specialized prompt/model. Cheap model routes, expensive model handles only hard cases.
- **Parallelization** - fan work out (sectioning) or run the same task N times and vote (voting). Faster, more reliable.
- **Orchestrator-workers** - a lead model decomposes a task, dispatches workers, synthesizes. For work whose subtasks aren't known upfront.
- **Evaluator-optimizer** - one model produces, another critiques, loop until it passes. Great when you have clear quality criteria.

### Agents (LLM in a loop)
Loop: model reads context → picks a tool → tool runs → result appended → repeat until the model emits a final answer or a stop condition hits.
- Give it a clear goal, good tools, and a hard stop (max steps, budget, timeout).
- Checkpoint and let it verify its own work against criteria.
- **When NOT to use:** known fixed steps (use a workflow), one-shot tasks (just prompt), or anything where a wrong action is expensive and unguarded.

## RAG (retrieval-augmented generation)
Inject knowledge the model doesn't have, at query time, instead of fine-tuning or stuffing everything.

Pipeline: **ingest** (load → chunk → embed → store) then **query** (embed query → retrieve top-k → optionally rerank → assemble context → generate with citations).

- **Chunking:** semantic or structural boundaries beat fixed-size. Typical 200-800 tokens with small overlap. Bad chunking is the #1 RAG failure.
- **Retrieval:** start with vector (semantic) search. Upgrade to **hybrid** (vector + keyword/BM25) when exact terms, names, or codes matter.
- **Reranking:** a cross-encoder reorders the top-k for relevance. Cheap quality win for noisy corpora.
- **Query rewriting:** expand/clarify the user query before retrieval (multi-query, HyDE) when questions are terse.
- **Assembly:** put the most relevant chunks where the model attends best, cite sources, tell the model to answer only from context and say "not in the docs" otherwise.
- **When you don't need RAG:** the knowledge fits in context, or it's static and small. Just put it in the prompt (and cache it).

## Memory
Context windows are large but finite and not free. Memory tiers:
- **Working/short-term** - the current context window (recent turns, active task state).
- **Long-term** - vector store or DB of facts/docs/past interactions, retrieved like RAG.
- **Episodic** - summaries of past sessions ("what we did last time").
- **Compaction** - when context fills, summarize older turns into a compact note and drop the raw history. Summarize, don't truncate blindly.

For Christian's local agents, long-term memory = his Obsidian vault + a small embedding index (see stack-playbook); route saves through `memory-hygiene`.

## Context engineering
The discipline that decides quality more than model choice.
- **Right info, right place, right amount.** Retrieve what's relevant; don't dump everything.
- **Context rot:** more tokens is not better. Irrelevant or contradictory context degrades answers and raises cost. Curate.
- **Structure it:** use clear sections/XML so the model can find pieces. Put instructions and the question at strong-attention positions.
- **Cache the static parts** (system prompt, big reference blocks) to cut cost and latency.

## Tool design
- One clear purpose per tool, descriptive name, typed schema, documented args.
- Return structured, model-readable results including errors ("not found", "rate limited") so the model can recover.
- Make actions idempotent or guarded. Side-effecting tools need confirmation or sandboxing.
- Fewer, well-named tools beat many overlapping ones. The model picks better.
- Expose tools cleanly via MCP when they should be reusable across apps (`mcp-builder`).

## Multi-agent
Worth it when subtasks are **parallelizable** and need **separate context** (e.g., research over many sources at once). Pattern: orchestrator splits work, workers run in isolation, orchestrator merges. Costs multiply with agent count, so only when breadth or isolation genuinely pays. A single agent with good tools beats a multi-agent maze for most tasks.

## Failure modes to design against
- **Error compounding** in long agent loops: one bad step poisons the rest. Add verification and step caps.
- **Context overflow / rot:** bloated or stale context. Compact and curate.
- **Tool misuse:** vague schemas cause wrong calls. Tighten descriptions, validate args.
- **Silent hallucination:** no grounding. Require citations and "I don't know".
- **Runaway cost/latency:** no budget. Cap max_tokens, steps, and route by difficulty.
