"""Lesson 0007 — Human-in-the-loop: approve before tools run.

Uses create_agent's interrupt_before=["tools"] to pause right before a tool
executes. A human (or your backend) inspects the planned tool call and either
approves it or denies it. Requires a checkpointer (interrupts need persisted
state).

Requires GROQ_API_KEY (free from console.groq.com) in project/.env.
"""

import os
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_core.messages import ToolMessage
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import Command

load_dotenv()


@tool
def get_order_status(order_id: str) -> str:
    """Look up the current status of a customer order by its ID."""
    return f"Order {order_id}: shipped 2026-08-01, arriving 2026-08-04."


def _text(content):
    if isinstance(content, list):
        return "".join(b.get("text", "") for b in content if isinstance(b, dict))
    return content


def _plan(ai_message):
    return ai_message.tool_calls or ai_message.additional_kwargs.get("function_call")


if __name__ == "__main__":
    if not os.getenv("GROQ_API_KEY") or "REPLACE" in os.getenv("GROQ_API_KEY", ""):
        raise SystemExit("Add your GROQ_API_KEY to project/.env first.")

    # Groq is OpenAI-compatible: use ChatOpenAI pointed at Groq's base URL.
    model = ChatOpenAI(
        model="qwen/qwen3.6-27b",
        base_url="https://api.groq.com/openai/v1",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0,
    )
    agent = create_agent(
        model=model,
        tools=[get_order_status],
        system_prompt="You are a support assistant. Use tools to answer.",
        checkpointer=MemorySaver(),
        interrupt_before=["tools"],  # pause BEFORE executing any tool
    )

    config = {"configurable": {"thread_id": "hitl-console"}}

    question = input("Your question: ").strip()
    if not question:
        question = "Look up order A123."

    # First step may already pause (the graph stops before the tool).
    result = agent.invoke({"messages": [{"role": "user", "content": question}]}, config)

    # Loop: while the graph is paused before a tool, ask a HUMAN at the console.
    while True:
        state = agent.get_state(config)
        if state.next != ("tools",):
            break  # graph finished -> no pending tool call

        ai = result["messages"][-1]
        plan = ai.tool_calls or ai.additional_kwargs.get("function_call")
        print("\nPlanned tool call:", plan)
        choice = input("Approve this action? [y/n] ").strip().lower()

        if choice == "y":
            print("-> approved, running tool...")
            result = agent.invoke(Command(resume=True), config)
        else:
            print("-> denied.")
            # Inject a denial as the tool's result; the tool never runs.
            tool_call_id = (ai.tool_calls[0]["id"] if ai.tool_calls
                            else ai.additional_kwargs["function_call"].get("id"))
            agent.update_state(
                config,
                {"messages": [ToolMessage(content="Denied by operator.", tool_call_id=tool_call_id)]},
                as_node="tools",
            )
            result = agent.invoke(None, config)

    print("\nASSISTANT:", _text(result["messages"][-1].content))
