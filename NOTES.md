# NOTES — working scratchpad

- User prefers being guided step-by-step through setup (said "help me set up").
- Workspace is Python-only for LangChain. No JS/TS.
- Project code lives in `project/` (`.venv`, `.env`, `main.py`). Teaching artifacts (lessons/reference/assets) live at root.
- LangChain current API as of 2026: LCEL (`|`) for chains; `create_agent` for agents (replaces AgentExecutor). Confirm before teaching agents.
- First lesson (0001) shipped. Next planned: retrieval/RAG over user docs.
- Open lessons with: `open lessons/0001-*.html` (macOS).

## Teaching style notes
- User is NOT fluent in Python basics (asked if `[(),()]` was "two dicts"). Explain Python syntax (tuples vs dicts, f-strings, list comprehensions) in plain language when it appears. Keep code minimal + commented.
- Lessons built + verified: 0001 (first chain, Gemini), 0002 (few-shot + context placeholder, key-free), 0003 (RAG), 0004 (tool use / agents), 0005 (retrieval-as-tool), 0006 (chat memory), 0007 (human-in-the-loop). The support/QA assistant mission is now feature-complete at the prototype level. Next: deploy, streaming, or real APIs.
- Lessons that only render prompts (`.invoke()`) need NO API key — great for guaranteed wins.

## RAG (Lesson 0003) — key facts
- Embedding model: `gemini-embedding-001` (dim 3072). `text-embedding-004` is 404/deprecated.
- Deps for RAG: `numpy` (needed by InMemoryVectorStore cosine) + `langchain-text-splitters`.
- Used `InMemoryVectorStore` (no Chroma/FAISS native build). `retriever | format_docs` fills `{context}`.
- Files: `project/rag_demo.py`, `project/docs/support_faq.txt`. Runs end-to-end (verified).
- Next lesson (0004): tool use / agents — the other half of the mission.

## Tool use / agents (Lesson 0004) — key facts
- Current factory: `from langchain.agents import create_agent` (2026; AgentExecutor is legacy). Returns a LangGraph CompiledStateGraph.
- Tools via `@tool` decorator (docstring + type hints -> schema). `create_agent(model=ChatGoogleGenerativeAI(...), tools=[...], system_prompt=...)`.
- Invoke: `agent.invoke({"messages": [{"role":"user","content":q}]})`.
- GOTCHA: Gemini final message `.content` is a LIST of blocks `[{"type":"text","text":...}]`. Flatten to get plain text; don't print raw.
- Files: `project/tools_demo.py` (verified working). Next: wrap RAG retriever as a tool, or add memory/HITL.

## Quiz component (assets/quiz.js) — CORRECT FORMAT
- Quizzes MUST store JSON in a `<script type="application/json">` block INSIDE the `.quiz` div, NOT in a `data-quiz='...'` attribute.
- WHY: apostrophes/quotes/`<`/`&` inside a single-quoted HTML attribute break the attribute and cause "Quiz error: invalid JSON". The script-block form is treated as raw text and is safe.
- Verify quizzes with the Python HTMLParser check (see session where this was fixed): extract `script[type=application/json]` and `json.loads` each.

## Model naming gotcha (2026-08-12)
- Gemini model IDs get retired for NEW API keys (e.g. `gemini-2.5-flash` → 404 "no longer available to new users"). ALWAYS use the `gemini-flash-latest` alias in code instead of a pinned name. Verify current models at ai.google.dev/gemini-api/docs/models.
- Confirmed: `main.py` runs end-to-end with `ChatGoogleGenerativeAI(model="gemini-flash-latest")` on the free tier.

## Retrieval-as-tool (Lesson 0005) — key facts
- Combines 0003 (RAG) + 0004 (tools): wrap the retriever as a `@tool` so one agent can search docs AND call action tools.
- `search_faq` tool captures `retriever` from the enclosing scope (closure). `create_agent(tools=[search_faq, get_order_status])`.
- Verified: one question triggered BOTH tools (refund policy from FAQ + order status). File: `project/agent_with_retrieval_tool.py`.

## Chat memory (Lesson 0006) — key facts
- `create_agent(..., checkpointer=MemorySaver())` + `config={"configurable":{"thread_id":"user-1"}}`. Reuse thread_id across turns = agent recalls history.
- Verified: Turn 2 ("is THAT order refund-eligible?") resolved A123 from Turn 1. File: `project/agent_with_memory.py`.
- Without a checkpointer, every `.invoke` starts fresh.

## Human-in-the-loop (Lesson 0007) — key facts
- `interrupt_before=["tools"]` + checkpointer pauses the graph right before any tool runs. Inspect plan in last `AIMessage.tool_calls`.
- APPROVE: `agent.invoke(Command(resume=True), config)` -> tool runs.
- DENY: inject denial via `agent.update_state(config, {"messages":[ToolMessage(content="Denied.", tool_call_id=ai.tool_calls[0]["id"])]}, as_node="tools")` -> tool never runs; model sees denial.
- GOTCHA: `result["__interrupt__"]` does NOT exist in this LangGraph version; use `agent.get_state(config)` or read the last AIMessage. `Command(resume=False)` / `Command(resume="...")` STILL run the tool — only update_state denies.
- Verified both paths. File: `project/agent_with_hitl.py`. Source: docs.langchain.com/oss/python/langgraph/concepts/human_in_the_loop

## Provider swap to Groq (chat only) — 2026-08-13
- User hit Gemini free-tier limits. Swapped the CHAT model in Lessons 0005/0006/0007 to Groq (free tier, console.groq.com).
- Groq is OpenAI-compatible: `from langchain_openai import ChatOpenAI`; `ChatOpenAI(model="llama-3.3-70b-versatile", base_url="https://api.groq.com/openai/v1", api_key=os.getenv("GROQ_API_KEY"), temperature=0)`. `langchain-openai` 1.4.3 already installed.
- Model options: `llama-3.3-70b-versatile` (best quality/tool use), `llama-3.1-8b-instant` (fast/cheap), `gemma2-9b-it` (Google's open model).
- GOTCHA (2026-08-13): `llama-3.3-70b-versatile` on Groq has a MULTI-TOOL bug — single tool works, but with 2+ tools it emits the legacy `<function=name{...}` format and Groq rejects it ("Failed to call a function... tool_use_failed"). `gemma2-9b-it` is decommissioned. FIX: use `qwen/qwen3.6-27b` (verified: calls 2 tools correctly, good answers, light on free-tier limits) or `openai/gpt-oss-120b` (best quality). All three lessons (0005-0007) now default to `qwen/qwen3.6-27b`.
- GOTCHA: **Groq has NO embeddings API.** Lesson 0005's `search_faq` retriever still uses `GoogleGenerativeAIEmbeddings` (light usage). If those also hit limits, swap to local `OllamaEmbeddings(model="nomic-embed-text")` (commented alternative in `agent_with_retrieval_tool.py`). 0006/0007 are pure chat/agents -> fully Groq.
- `GROQ_API_KEY=REPLACE_WITH_YOUR_GROQ_KEY` added to `project/.env` (keep `GOOGLE_API_KEY` for 0005 embeddings).
- The `_text()` flatten helper still works: Groq returns plain-string `content`; Gemini returned a list of blocks — the `isinstance(content, list)` guard handles both.

## Embeddings swapped to Cohere (2026-08-13)
- User had a Cohere key; swapped Lesson 0005's retriever embeddings from Google to Cohere so 0005-0007 need NO Google key.
- `pip install langchain-cohere` (pure-Python, no native build). Import `from langchain_cohere import CohereEmbeddings`.
- Model: `embed-english-v3.0` (1024-dim, English). Multilingual alt: `embed-multilingual-v3.0`. Reads `COHERE_API_KEY` env.
- Works directly with `InMemoryVectorStore` (standard Embeddings interface). `COHERE_API_KEY` added to `project/.env`.
- Now: Lesson 0005 = Groq (chat) + Cohere (embeddings); 0006/0007 = Groq (chat). Google/Gemini only used by earlier Lessons 0001-0004 (still rate-limited).

## Provider decision (2026-08-12)
- User chose **Gemini** over OpenAI. Project uses `langchain-google-genai` 4.3.3, `ChatGoogleGenerativeAI(model="gemini-2.5-flash")`, key in `GOOGLE_API_KEY` (free tier, Google AI Studio).
- Install caveat: `cryptography` must build from source on this Mac (no system OpenSSL headers). Fix: `export OPENSSL_DIR=/usr/local/Cellar/openssl@3/3.6.1` before `pip install`. Recorded so future installs (e.g. adding more deps) don't hit the same wall.
- Implication for RAG later: embeddings should use Google's `GoogleGenerativeAIEmbeddings` to stay on one provider/key — teach that when we reach retrieval.
