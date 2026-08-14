# Learning Record 0009 — Deploy: CLI Assistant

**Date:** 2026-08-13
**Lesson:** 0008-deploy-cli-assistant
**Concept:** Packaging the agent into a runnable chat app (RAG + tools + memory + streaming)

## Profile / affective
- User chose "Finish the assistant (deploy/APIs)" over deeper LangGraph internals — wants a usable artifact, not more theory.
- Comfortable running Python files; motivated by a tangible "I can talk to it" result.

## What was learned
- A deployed assistant is just the agent + a loop: read user input -> `agent.stream` -> print tokens -> repeat, with a fixed `thread_id` for session memory.
- Streaming: `agent.stream({"messages":[...]}, config, stream_mode="messages")` yields `(chunk, metadata)`; filter `AIMessageChunk` with content to print only the assistant's text (suppress tool-result chunks).
- `MemorySaver` is in-memory: memory lasts only while the process runs; resets on exit. Production needs a DB-backed checkpointer.
- Web deployment (FastAPI) and real tool backends are presented as the natural extensions.

## Evidence
- `project/support_assistant.py` written: Cohere retriever + 3 tools (search_faq closure, get_order_status, check_refund_eligibility) + create_agent(checkpointer=MemorySaver()) + CLI loop with streaming. Syntax verified; streaming mechanism verified separately with Groq key (mock tools): tokens printed, memory resolved "A123" across turns.
- Lesson 0008 HTML written with code excerpt, run steps, production notes, 3 quizzes.

## Gaps / misconceptions
- Full file not executed end-to-end here (needs user's real COHERE_API_KEY for embeddings); the only novel piece (streaming CLI loop) was verified in isolation. Cohere embeddings path already proven when user ran Lesson 0005.

## Next suggested
- Turn the CLI into a FastAPI `/chat` endpoint, or wire mock tools to real APIs. Optionally durable (DB) checkpointer.
