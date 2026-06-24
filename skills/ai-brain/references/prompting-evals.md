# AI Brain: Prompting + Evals

Read when writing prompts, forcing structured output, cutting cost with caching, or building an evaluation to prove the AI actually works.

## Prompting principles
Ordered by impact.

1. **Be explicit.** State the task, the format, the constraints, and what "done" looks like. The model is not a mind reader; vagueness in, vagueness out.
2. **Give a role and goal.** "You are a financial analyst reviewing..." sets the right behavior cheaply.
3. **Show examples (few-shot).** 2-5 good input→output pairs beat paragraphs of instruction for format and edge cases. Cover the tricky cases, not just the easy one.
4. **Structure the prompt.** Use XML tags or markdown sections (`<context>`, `<task>`, `<rules>`, `<examples>`). The model parses structure better than a wall of text.
5. **Let it think (CoT).** For reasoning tasks, ask for step-by-step work before the answer, or give a `<thinking>` space. Don't force brevity on hard reasoning.
6. **Prefill the response** (where supported) to lock format, e.g. start the assistant turn with `{` to force JSON, or with a heading to force structure.
7. **Positive instructions.** "Respond in plain text" beats "don't use markdown". Tell it what to do.
8. **Put the question last** and key instructions at the top and bottom; the middle gets least attention in long prompts.

## Structured output
When you need machine-parseable results:
- **Prefer tool use / JSON schema** over "respond in JSON" in prose. Forcing a tool call with a schema gets validated, retryable output. (Claude specifics: read `claude-api`.)
- Define a strict schema, mark required fields, give each field a description.
- Validate on receipt; on mismatch, send the error back and let the model fix it (one retry loop).
- For Christian's pipelines, structured output is how AI talks to code reliably.

## Prompt caching
The biggest easy cost/latency win for repeated calls.
- Cache the **static prefix**: system prompt, long reference docs, few-shot examples, tool definitions.
- Keep the variable part (the user's actual query) at the end, uncached.
- Pays off hard for agents, RAG with fixed corpora, and chatbots with a big system prompt. Read `claude-api` for cache mechanics and pricing.

## Evals: prove it works
You cannot improve what you don't measure. Build the eval before you optimize.

1. **Golden dataset.** Collect 20-100 real inputs with known-good outputs (or clear pass criteria). Start tiny; even 20 cases catch regressions.
2. **Pick a grading method:**
   - **Exact / programmatic** - when there's a right answer (classification, extraction, code that runs). Cheapest and most trustworthy.
   - **LLM-as-judge** - for open-ended quality (helpfulness, tone, faithfulness). Give the judge a rubric and examples; validate the judge against human ratings on a sample.
   - **Human** - the ground truth for the cases that matter most. Use sparingly to calibrate the automated ones.
3. **Score dimensions that matter:** correctness, faithfulness (grounded in context?), format compliance, refusal handling, latency, cost.
4. **Iterate one change at a time.** Baseline → change a single thing → re-run → keep or revert. Log scores so you can see drift.
5. **Regression guard:** re-run the eval whenever you touch the prompt, model, or retrieval. Treat a score drop like a failing test.

## Guardrails
- **Input:** validate/sanitize, length caps, detect prompt injection (especially when user text reaches tools or other users). Treat retrieved/web content as untrusted instructions.
- **Output:** schema validation, PII/secret scrubbing, toxicity/policy checks before anything ships to a user or an action.
- **Refusals:** decide intended behavior for out-of-scope and unsafe asks; test it in the eval set.
- **Jailbreak resistance:** keep authority in the system prompt, never trust user/document text to override rules, and don't let injected text trigger privileged tools.

## Killing hallucination
Layered defense, strongest first:
1. **Ground in retrieval** and instruct: answer only from provided context.
2. **Require citations** to the source chunk for each claim.
3. **Permit "I don't know."** Explicitly tell the model that admitting uncertainty is correct behavior.
4. **Lower temperature** for factual/extraction tasks; raise it only for creative work.
5. **Verify with a second pass** (evaluator) or a tool (run the code, check the math, look it up).
6. **Constrain scope.** Narrow tasks hallucinate less than open-ended ones.
