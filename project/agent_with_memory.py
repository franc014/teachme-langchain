"""Lesson 0006 — Chat memory: the agent remembers earlier turns.

Uses create_agent's checkpointer (LangGraph memory). Passing the same
thread_id across invocations lets the agent recall prior messages — so a
later "is THAT order refund-eligible?" resolves "that order" from context.

Requires GROQ_API_KEY (free from console.groq.com) in project/.env.
"""

import os
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import MemorySaver

load_dotenv()


@tool
def get_order_status(order_id: str) -> str:
    """Look up the current status of a customer order by its ID."""
    return f"Order {order_id}: shipped 2026-08-01, arriving 2026-08-04."


@tool
def check_refund_eligibility(order_id: str, return_date: str) -> str:
    """Check whether an order is eligible for a refund given its return date (YYYY-MM-DD)."""
    from datetime import date
    days = (date.fromisoformat(return_date) - date(2026, 7, 20)).days
    ok = 0 <= days <= 30
    return f"Order {order_id}: {'eligible' if ok else 'not eligible'} for refund ({days} days since purchase)."


def _text(content):
    if isinstance(content, list):
        return "".join(b.get("text", "") for b in content if isinstance(b, dict))
    return content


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
    # The checkpointer stores conversation state per thread_id.
    agent = create_agent(
        model=model,
        tools=[get_order_status, check_refund_eligibility],
        system_prompt="You are a support assistant. Use tools to answer.",
        checkpointer=MemorySaver(),
    )

    # Same thread_id across turns => the agent remembers.
    config = {"configurable": {"thread_id": "user-1"}}

    turn1 = agent.invoke(
        {"messages": [{"role": "user", "content": "Look up order A123 for me."}]},
        config,
    )
    print("TURN 1:", _text(turn1["messages"][-1].content))

    turn2 = agent.invoke(
        {"messages": [{"role": "user", "content": "Is that order refund-eligible if returned on 2026-08-10?"}]},
        config,
    )
    print("\nTURN 2:", _text(turn2["messages"][-1].content))
