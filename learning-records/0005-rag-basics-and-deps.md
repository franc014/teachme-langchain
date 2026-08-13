# RAG basics completed; embedding model & deps noted

Session 2026-08-12 — Lesson 0003 built and run successfully (answered a refund question from `docs/support_faq.txt`).

**What the learner can now do:** build a full RAG pipeline — load → split (`RecursiveCharacterTextSplitter`) → embed+store (`InMemoryVectorStore`) → retrieve (`as_retriever(k=3)`) → generate, composed in LCEL as `{"context": retriever | format_docs, "question": RunnablePassthrough()} | prompt | model | parser`. Verified working end-to-end.

**Non-obvious facts worth keeping (avoid re-debugging):**
- **Embedding model:** `gemini-embedding-001` is the current Google embedding model (dim 3072). `text-embedding-004` now 404s — same churn pattern as chat models (LR-0003). When in doubt, probe candidate names against the live API.
- **Deps added for RAG:** `numpy` (InMemoryVectorStore's cosine similarity requires it) and `langchain-text-splitters`. Both pure-Python installs; no build issues on Python 3.13.
- **InMemoryVectorStore** chosen over Chroma/FAISS to avoid native-build headaches; fine for learning and small corpora.

**ZPD:** User has now done first chain → prompt patterns → RAG. The remaining mission half is **tool use / agents** (the "agent" in "support/QA assistant"). Next lesson: tools + `create_agent`, or a simple tool-calling chain.
