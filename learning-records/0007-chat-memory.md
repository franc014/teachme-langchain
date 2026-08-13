# Learning Record 0007 — Chat Memory

**Date:** 2026-08-13
**Lesson:** 0006-chat-memory
**Concept:** Conversation memory in agents via checkpointer + thread_id

## Profile / affective
- User is in "continue building" mode, comfortable letting the agent pick the next step. No friction, no confusion signals.
- Getting fluent enough to absorb multi-turn state concepts without hand-holding.

## What was learned
- `create_agent` returns a LangGraph `CompiledStateGraph`; memory is added with `checkpointer=MemorySaver()` plus a `thread_id` in the config.
- Reusing the same `thread_id` across turns loads prior message history, so the agent resolves references like "that order" from context.
- Without a checkpointer every `.invoke` starts fresh (no memory).

## Evidence
- `project/agent_with_memory.py` built and run: Turn 1 looked up order A123; Turn 2 ("is that order refund-eligible if returned on 2026-08-10?") correctly answered about A123 — proving recall.

## Gaps / misconceptions
- None surfaced. The closure/tool concept from 0005 already established; memory built on it cleanly.

## Next suggested
- Human-in-the-loop approval (next lesson) to gate risky tool actions.
