# Python fluency level & pacing signal

Observed 2026-08-12 (during Lesson 0001→0002 work).

**What:** The user asked whether `[(), ()]` inside `from_messages` was "two dicts" — indicating they do not yet reliably distinguish Python **tuples** from **dicts**, nor read list/tuple literals confidently. They otherwise follow LangChain concepts well once the Python syntax is explained.

**Implication for teaching:** Don't assume fluency in Python basics. When a lesson introduces a Python construct (tuples, dicts, f-strings, list comprehensions, `for` loops), add a one-line plain explanation. Keep code minimal and heavily commented. This is consistent with the "some coding" self-rating in LR-0001.

**Progress:** Completed Lesson 0001 (first LCEL chain, Gemini, fixed model-404 via `gemini-flash-latest` alias) and Lesson 0002 (few-shot + `{context}` placeholder, key-free). Ready for Lesson 0003: wiring a retriever to fill `{context}` (RAG).
