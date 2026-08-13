# Gemini model names churn — use the `latest` alias

Learned 2026-08-12 (session debugging `main.py`).

**What happened:** `gemini-2.5-flash` returned `404 NOT_FOUND: ... no longer available to new users`. Google retires specific model IDs for new API keys, so hardcoded model names go stale fast.

**Decision:** Use the `gemini-flash-latest` alias (always points to the newest Flash model on the free tier) instead of a pinned name like `gemini-2.5-flash` / `gemini-3.5-flash`. Confirmed working: `main.py` now returns a real answer with `model="gemini-flash-latest"`.

**Implication:** When a model 404s, the fix is almost always "use a newer model ID or the `latest` alias." Before reporting a code bug, check `ai.google.dev/gemini-api/docs/models`. The same churn applies to embeddings later — prefer the current embedding model documented there.

**Evidence:** Error reproduced and fixed by switching to the alias; end-to-end run succeeded.
