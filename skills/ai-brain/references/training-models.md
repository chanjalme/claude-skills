# AI Brain: Training + Models

Read when choosing between prompt/RAG/fine-tune, working with embeddings or vector DBs, or picking a model.

## The big decision: prompt vs RAG vs fine-tune
Climb in this order, each step costs more time, money, and maintenance.

| Need | Use | Why |
|---|---|---|
| Better behavior/format | **Prompt + few-shot** | Free, instant, reversible. Try this first, always. |
| Model lacks specific/fresh knowledge | **RAG** | Inject facts at query time. Updatable, citable. |
| Consistent style/format at scale, or a small cheap model doing one narrow task | **Fine-tune** | Bakes behavior in. Lowers per-call cost/latency. |
| Brand-new capability or reasoning the base model can't do | **Bigger/better base model** | No amount of tuning adds reasoning a small model lacks. |

**Key rule: fine-tuning teaches behavior, not facts.** For knowledge, use RAG. People reach for fine-tuning to "add knowledge" and it fails: the model gets the style right and the facts wrong.

## Fine-tuning
- **Good for:** locking an output format/tone, domain-specific style, classification, or making Haiku/an 8B model match a bigger model on one narrow task (cheaper, faster at scale).
- **Bad for:** injecting changing facts, broad new reasoning, anything you can't gather clean training data for.
- **Cost:** needs hundreds to thousands of clean labeled examples, plus an eval set, plus retraining when behavior needs to change. Often more expensive than a good prompt over the project's life.
- **Variants you should know by name:** full fine-tune (expensive), **LoRA/QLoRA** (parameter-efficient, cheap, common for open models), instruction tuning, **DPO/RLHF** (align to preferences). For most product work, LoRA on an open model or a hosted fine-tune API is the practical path.

## Embeddings
Vectors that capture meaning; nearby vectors = similar meaning.
- **Use for:** semantic search, RAG retrieval, clustering, deduplication, recommendation, classification by nearest-neighbor.
- **Pick a model** by quality vs dimension vs cost; smaller dims = cheaper/faster storage and search. Stay on one embedding model per index (you can't mix spaces); re-embed everything if you switch.
- **Similarity:** cosine is the default. Normalize vectors.
- **Cost note:** embedding a corpus is a one-time cheap batch; re-embed only changed docs.

## Vector databases
Store + search embeddings at scale.
- **pgvector** (Postgres extension) - best default if you already have Postgres; one DB for data + vectors.
- **Chroma / FAISS** - local, lightweight, great for prototypes and small/local apps. FAISS is a library, not a server.
- **Qdrant / Weaviate / Milvus** - dedicated, scale + hybrid search + filtering.
- **Pinecone** - managed, zero-ops, you pay for it.
- **When you don't need one:** under ~10k chunks, a flat in-memory cosine search (NumPy) or SQLite + a vector extension is plenty. Don't stand up infra for a toy.

## The model landscape
- **Closed, hosted:** Claude (Anthropic), GPT (OpenAI), Gemini (Google). Best quality/agentic/long-context. Read `claude-api` for Claude IDs, pricing, context limits, caching. Don't quote model facts from memory.
- **Open weights:** Llama, Qwen, Mistral, DeepSeek, Gemma. Run hosted (Groq, Together, Fireworks) or local. Good for cost, control, privacy, fine-tuning.
- **Local:** Ollama / llama.cpp / LM Studio on the Mac. **Quantization** (4-bit/8-bit) shrinks models to fit RAM at a small quality cost. Great for private, offline, or high-volume cheap inference; weaker than frontier models on hard reasoning.
- **Size intuition:** small (1-8B) for routing/classification/simple chat; mid (8-70B) for solid general work; frontier (large closed) for hard reasoning, long context, agentic reliability.

## The cost-latency-quality triangle
Pick two, design around the third. Tactics:
- **Model routing:** cheap/fast model handles easy cases and routing; escalate only hard cases to the expensive model. Often cuts cost 5-10x.
- **Cascade:** try the small model, verify, fall back to the big one only on low confidence.
- **Right-size context:** retrieve less, cache static parts, cap max_tokens.
- **Batch** offline work; **stream** for perceived latency in chat.
- **Distill:** use a frontier model to generate training data, fine-tune a small model to do the narrow job cheaply.
