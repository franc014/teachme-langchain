"""Lesson 0003 — RAG: answer questions over your own documents.

This connects a RETRIEVER to the {context} slot from Lesson 0002, so the
model answers from your docs instead of from memory. Uses an in-memory
vector store (no Chroma/FAISS install) and Google's embeddings (one key).

Requires GOOGLE_API_KEY in project/.env (needed for both embeddings and the model).
"""

import os
from dotenv import load_dotenv

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

load_dotenv()

# 1. Load your document. (Swap this file for your own later.)
with open("docs/support_faq.txt", encoding="utf-8") as f:
    text = f.read()
doc = Document(page_content=text)

# 2. Split into chunks small enough to retrieve and fit in context.
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents([doc])

# 3. Embeddings + in-memory vector store.
#    gemini-embedding-001 is the current Google embedding model (2026).
embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
vectorstore = InMemoryVectorStore.from_documents(chunks, embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# 4. Prompt reuses the {context} slot pattern from Lesson 0002.
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a support assistant. Answer ONLY from the context. "
            "If the answer is not in the context, say you don't know.",
        ),
        ("human", "Context:\n{context}\n\nQuestion: {question}"),
    ]
)

# 5. Turn retrieved Documents into one text block for the {context} slot.
def format_docs(docs):
    return "\n\n".join(d.page_content for d in docs)

# 6. The RAG chain (LCEL). The retriever fills {context}; the question passes through.
model = ChatGoogleGenerativeAI(model="gemini-flash-latest", temperature=0)
rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | model
    | StrOutputParser()
)


if __name__ == "__main__":
    if not os.getenv("GOOGLE_API_KEY") or "REPLACE" in os.getenv("GOOGLE_API_KEY", ""):
        raise SystemExit("Add your GOOGLE_API_KEY to project/.env first.")

    #question = "How long do I have to return an item, and is return shipping free?"
    #question = "Time warranty of the Nimbus Planner?"
    question = "Am I smart?"
    answer = rag_chain.invoke(question)
    print(answer)
