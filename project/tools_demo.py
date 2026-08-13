"""Lesson 0004 — Tool use: an agent that calls functions.

This builds a support assistant that can CALL TOOLS (mock order lookups) to
answer questions, instead of guessing. Uses the current `create_agent` factory
(the 2026 replacement for the old AgentExecutor).

Requires GOOGLE_API_KEY in project/.env.
"""

import os
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# --- Tools ---------------------------------------------------------------
# A tool is just a Python function with a docstring + type hints.
# LangChain turns those into a schema the model can call.

@tool
def get_order_status(order_id: str) -> str:
    """Look up the current status of a customer order by its ID."""
    # In a real app this would hit your database / API.
    return f"Order {order_id}: shipped 2026-08-01, arriving 2026-08-04."

@tool
def check_refund_eligibility(order_id: str, return_date: str) -> str:
    """Check whether an order is eligible for a refund given its return date (YYYY-MM-DD)."""
    # Mock rule: eligible within 30 days of purchase (2026-07-20).
    from datetime import date
    purchased = date(2026, 7, 20)
    returned = date.fromisoformat(return_date)
    days = (returned - purchased).days
    ok = 0 <= days <= 30
    return f"Order {order_id}: {'eligible' if ok else 'not eligible'} for refund ({days} days since purchase)."


# --- Agent ---------------------------------------------------------------
model = ChatGoogleGenerativeAI(model="gemini-flash-latest", temperature=0)

agent = create_agent(
    model=model,
    tools=[get_order_status, check_refund_eligibility],
    system_prompt=(
        "You are a support assistant. Use the available tools to answer "
        "customer questions accurately. Only call a tool when needed."
    ),
)


if __name__ == "__main__":
    if not os.getenv("GOOGLE_API_KEY") or "REPLACE" in os.getenv("GOOGLE_API_KEY", ""):
        raise SystemExit("Add your GOOGLE_API_KEY to project/.env first.")

    question = "What is the status of order A123, and is it eligible for a refund if returned on 2026-11-10?"
    result = agent.invoke({"messages": [{"role": "user", "content": question}]})

    # The final answer is the last message. Gemini returns content as a list of
    # blocks (e.g. [{"type": "text", "text": "..."}]), so flatten it to text.
    last = result["messages"][-1]
    content = last.content
    if isinstance(content, list):
        answer = "".join(
            b.get("text", "") for b in content if isinstance(b, dict)
        )
    else:
        answer = content
    print(answer)
