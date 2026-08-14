"""Lesson 0005 — Retrieval as a tool: one agent that searches docs AND acts.

Combines Lesson 0003 (RAG) and Lesson 0004 (tools). The FAQ retriever is
wrapped as a `search_faq` tool so the agent can decide to look up policy text
and also call action tools (e.g. order lookup) in a single conversation.

Requires GROQ_API_KEY (chat, free from console.groq.com) and COHERE_API_KEY
(retriever embeddings, free from cohere.com) in project/.env.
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

load_dotenv()

# --- Build the retriever (same as Lesson 0003) -------------------------
with open("docs/support_faq.txt", encoding="utf-8") as f:
    doc = Document(page_content=f.read())
    chunks = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50).split_documents([doc])
    # Embeddings come from Cohere (free trial). CohereEmbeddings reads
    # COHERE_API_KEY from the env. A local alternative (no cloud calls) is Ollama:
    #   from langchain_ollama import OllamaEmbeddings
    #   embeddings = OllamaEmbeddings(model="nomic-embed-text")
    embeddings = CohereEmbeddings(model="embed-english-v3.0")
    vectorstore = InMemoryVectorStore.from_documents(chunks, embeddings)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})


# --- Tools ----------------------------------------------------------------
# Closure: this tool captures the `retriever` built above.
@tool
def search_faq(question: str) -> str:
    """Search the company support FAQ for policy and how-to information."""
    docs = retriever.invoke(question)
    return "\n\n".join(d.page_content for d in docs)


@tool
def get_order_status(order_id: str) -> str:
    """Look up the current status of a customer order by its ID."""
    # Mock data; a real app would call your orders API.
    return f"Order {order_id}: shipped 2026-08-01, arriving 2026-08-04."


# --- Agent ----------------------------------------------------------------
# Groq is OpenAI-compatible: use ChatOpenAI pointed at Groq's base URL.
# Get a free key at console.groq.com and set GROQ_API_KEY in project/.env.
model = ChatOpenAI(
    model="qwen/qwen3.6-27b",
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0,
)
agent = create_agent(
    model=model,
    tools=[search_faq, get_order_status],
    system_prompt=(
        "You are a support assistant. Use the search_faq tool for policy "
        "questions and get_order_status for order lookups. Answer from the "
        "tool results."
    ),
)


def _text(content):
    if isinstance(content, list):
        return "".join(b.get("text", "") for b in content if isinstance(b, dict))
    return content


if __name__ == "__main__":
    if not os.getenv("GROQ_API_KEY") or "REPLACE" in os.getenv("GROQ_API_KEY", ""):
        raise SystemExit("Add your GROQ_API_KEY to project/.env first.")
    if not os.getenv("COHERE_API_KEY") or "REPLACE" in os.getenv("COHERE_API_KEY", ""):
        raise SystemExit("Add your COHERE_API_KEY to project/.env (needed for retriever embeddings).")

    question = (
        "What is our refund policy, and what is the status of order A123?"
    )
    result = agent.invoke({"messages": [{"role": "user", "content": question}]})
    print(_text(result["messages"][-1].content))
