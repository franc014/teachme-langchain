# Learner profile & mission baseline

Established in session 1. The user is building a **support / QA assistant agent** (answers over their own docs, combining RAG + tool use). They self-describe as having **"some coding"** experience — comfortable reading/writing basic Python, not a heavy software engineer. They needed hands-on help setting up the environment.

**Environment facts (verified this session):**
- System Python 3.13.12; LangChain installed at `langchain` 1.3.15 + `langchain-openai` 1.4.3 in `project/.venv`.
- No API key present yet; user must add `OPENAI_API_KEY` to `project/.env`.
- Recommend Python 3.11/3.12 when adding ChromaDB/RAG (3.13 works for basics; Chroma/Pydantic compat is safest on 3.11–3.12 per 2026 sources).

**Implications:** Teach incrementally with runnable examples. Floor the ZPD at "first chain" → retrieval → tools → agent. Avoid deep ML/architecture theory. Keep lessons short and completable.
