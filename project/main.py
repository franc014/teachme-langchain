"""Lesson 0001 — Your first LangChain chain (Gemini edition).

This is the smallest useful LangChain program:
    prompt | model | parser

It asks a Gemini model a question and prints the answer. Every later
lesson (prompting, RAG, agents) builds on this exact shape.
"""

import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()  # reads GOOGLE_API_KEY from .env


def build_chain():
    # 1. The prompt: a template with a {question} slot.
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a concise, friendly support assistant. "
                "Answer in one or two sentences.",
            ),
            ("human", "{question}"),
        ]
    )

    # 2. The model: Gemini, wrapped as a Runnable.
    #    `gemini-flash-latest` always points to the newest Flash model on the
    #    free tier, so this won't break when a specific model gets deprecated.
    model = ChatGoogleGenerativeAI(model="gemini-flash-latest", temperature=0)

    # 3. The output parser: turn the model's message into plain text.
    parser = StrOutputParser()

    # 4. Compose them with LCEL (the pipe operator).
    return prompt | model | parser


if __name__ == "__main__":
    if not os.getenv("GOOGLE_API_KEY") or "REPLACE" in os.getenv("GOOGLE_API_KEY", ""):
        raise SystemExit("Add your GOOGLE_API_KEY to project/.env first.")

    chain = build_chain()
    question = "In simple terms, what is a tsunami?"
    answer = chain.invoke({"question": question})
    print(answer)
