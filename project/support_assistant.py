"""Lesson 0008 — Deploy: a runnable support assistant (CLI chat app).

This is the capstone: it combines everything you've built into one app you can
actually run and talk to:
  - RAG retrieval tool (Cohere embeddings)  -> searches your FAQ
  - action tools (order status, refund check) -> takes actions
  - chat memory (checkpointer)               -> remembers the conversation
  - streaming                                -> tokens print as they arrive

Run it:
    ./.venv/bin/python support_assistant.py
Type 'exit' (or Ctrl-C) to quit. Needs GROQ_API_KEY (chat) + COHERE_API_KEY
(retriever embeddings) in project/.env.
"""

import os
from dotenv import load_dotenv

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_cohere import CohereEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import MemorySaver

load_dotenv()

# --- Retriever (Cohere embeddings; same idea as Lesson 0003/0005) ----------
with open("docs/support_faq.txt", encoding="utf-8") as f:
    doc = Document(page_content=f.read())
chunks = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50).split_documents([doc])
embeddings = CohereEmbeddings(model="embed-english-v3.0")
vectorstore = InMemoryVectorStore.from_documents(chunks, embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})


# --- Tools -----------------------------------------------------------------
# search_faq captures the retriever via a closure (Lesson 0005).
@tool
def search_faq(question: str) -> str:
    """Search the company support FAQ for policy and how-to information."""
    docs = retriever.invoke(question)
    return "\n\n".join(d.page_content for d in docs)


@tool
def get_order_status(order_id: str) -> str:
    """Look up the current status of a customer order by its ID."""
    # Mock data; a real app would call your orders API here.
    return f"Order {order_id}: shipped 2026-08-01, arriving 2026-08-04."


@tool
def check_refund_eligibility(order_id: str, return_date: str) -> str:
    """Check whether an order is eligible for a refund given its return date (YYYY-MM-DD)."""
    from datetime import date
    days = (date.fromisoformat(return_date) - date(2026, 7, 20)).days
    ok = 0 <= days <= 30
    return f"Order {order_id}: {'eligible' if ok else 'not eligible'} for refund ({days} days since purchase)."


# --- Agent (chat + memory) --------------------------------------------------
model = ChatOpenAI(
    model="qwen/qwen3.6-27b",
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0,
)
agent = create_agent(
    model=model,
    tools=[search_faq, get_order_status, check_refund_eligibility],
    system_prompt=(
        "You are a customer support assistant. Use search_faq for policy "
        "questions from the FAQ, get_order_status to look up orders, and "
        "check_refund_eligibility for refund questions. Answer concisely using "
        "the tool results."
    ),
    checkpointer=MemorySaver(),  # enables memory across the session
)

# One thread_id = one conversation. The checkpointer recalls it between turns.
CONFIG = {"configurable": {"thread_id": "cli-session"}}


def _text(content):
    if isinstance(content, list):
        return "".join(b.get("text", "") for b in content if isinstance(b, dict))
    return content


if __name__ == "__main__":
    if not os.getenv("GROQ_API_KEY") or "REPLACE" in os.getenv("GROQ_API_KEY", ""):
        raise SystemExit("Add your GROQ_API_KEY to project/.env first.")
    if not os.getenv("COHERE_API_KEY") or "REPLACE" in os.getenv("COHERE_API_KEY", ""):
        raise SystemExit("Add your COHERE_API_KEY to project/.env (retriever embeddings).")

    print("Support assistant ready. Type 'exit' to quit.\n")
    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not user_input:
            continue
        if user_input.lower() in ("exit", "quit"):
            break

        # Stream the assistant's reply token-by-token. We only print
        # AIMessageChunk text (not tool-result chunks) for a clean chat feel.
        print("Assistant: ", end="", flush=True)
        for chunk, _meta in agent.stream(
            {"messages": [{"role": "user", "content": user_input}]},
            CONFIG,
            stream_mode="messages",
        ):
            if getattr(chunk, "type", None) == "AIMessageChunk" and chunk.content:
                print(_text(chunk.content), end="", flush=True)
        print()  # newline after the response
