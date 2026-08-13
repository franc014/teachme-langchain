# Tool use / agents completed (Lesson 0004)

Session 2026-08-12 — Lesson 0004 built and run successfully (agent called `get_order_status` + `check_refund_eligibility` and answered).

**What the learner can now do:** define tools with the `@tool` decorator (docstring + type hints → schema), and compile an agent with `create_agent(model=, tools=, system_prompt=)` from `langchain.agents`. Run via `agent.invoke({"messages": [{"role":"user","content":q}]})`.

**Non-obvious facts (avoid re-debugging):**
- **`create_agent` is the current factory** (2026); `AgentExecutor` is legacy. `create_agent` returns a LangGraph `CompiledStateGraph`. Confirmed present in installed `langchain` 1.3.15.
- **Gemini message content is structured**: the final answer's `.content` is often a *list of blocks* `[{"type":"text","text":...}]`, not a plain string. Flatten it: `"".join(b["text"] for b in content if isinstance(b,dict))`. Don't `print(result["messages"][-1].content)` raw or you get a list dump.
- Tool-calling works with `ChatGoogleGenerativeAI` (Gemini function calling). No extra config needed beyond passing the tools list.
- `model` arg accepts a chat-model *instance* (we pass `ChatGoogleGenerativeAI(...)`), not just a string id.

**ZPD:** User has now done first chain → prompts → RAG → tool-use/agents. Both pillars of the support/QA assistant (knowledge + action) are covered. Natural next steps (defer unless asked): wrap RAG retriever as a tool, add chat history/memory, human-in-the-loop, or deploy.
