# Learning Record 0008 — Human-in-the-Loop

**Date:** 2026-08-13
**Lesson:** 0007-human-in-the-loop
**Concept:** Pausing agents before tool execution for human approval/denial

## Profile / affective
- User explicitly requested the three "natural next steps" (retrieval-as-tool, memory, HITL) be built in sequence. Engaged, trusting the curriculum.
- Might benefit from a deploy/integration lesson next (motivation = "make it real").

## What was learned
- `interrupt_before=["tools"]` + a checkpointer pauses the graph right before any tool runs.
- Inspect the planned call in the last `AIMessage.tool_calls`.
- APPROVE: `agent.invoke(Command(resume=True), config)`.
- DENY: `agent.update_state(config, {"messages":[ToolMessage(content="Denied.", tool_call_id=...)]}, as_node="tools")` — the tool never runs.

## Evidence
- `project/agent_with_hitl.py` built and run: approve branch returned real order status; deny branch returned "request was denied" with the tool skipped.

## Gaps / misconceptions to pre-empt next time
- Trap: `result["__interrupt__"]` does NOT exist in this LangGraph version (use `get_state` or read the last message). `Command(resume=False)` / `Command(resume="...")` STILL execute the tool — only `update_state` truly denies. Must teach this explicitly so the user doesn't ship a "deny" that doesn't deny.

## Next suggested
- Deploy the assistant (e.g. a simple FastAPI/CLI), add streaming, or wire real APIs in place of mock tools. Mission prototype is now complete.
