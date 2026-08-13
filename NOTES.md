# NOTES — working scratchpad

- User prefers being guided step-by-step through setup (said "help me set up").
- Workspace is Python-only for LangChain. No JS/TS.
- Project code lives in `project/` (`.venv`, `.env`, `main.py`). Teaching artifacts (lessons/reference/assets) live at root.
- LangChain current API as of 2026: LCEL (`|`) for chains; `create_agent` for agents (replaces AgentExecutor). Confirm before teaching agents.
- First lesson (0001) shipped. Next planned: retrieval/RAG over user docs.
- Open lessons with: `open lessons/0001-*.html` (macOS).

## Teaching style notes
- User is NOT fluent in Python basics (asked if `[(),()]` was "two dicts"). Explain Python syntax (tuples vs dicts, f-strings, list comprehensions) in plain language when it appears. Keep code minimal + commented.
- Lessons so far: 0001 (first chain, Gemini), 0002 (few-shot + context placeholder, key-free). Next: 0003 = RAG (retriever fills `{context}`).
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

## Provider decision (2026-08-12)
- User chose **Gemini** over OpenAI. Project uses `langchain-google-genai` 4.3.3, `ChatGoogleGenerativeAI(model="gemini-2.5-flash")`, key in `GOOGLE_API_KEY` (free tier, Google AI Studio).
- Install caveat: `cryptography` must build from source on this Mac (no system OpenSSL headers). Fix: `export OPENSSL_DIR=/usr/local/Cellar/openssl@3/3.6.1` before `pip install`. Recorded so future installs (e.g. adding more deps) don't hit the same wall.
- Implication for RAG later: embeddings should use Google's `GoogleGenerativeAIEmbeddings` to stay on one provider/key — teach that when we reach retrieval.
