"""Lesson 0002 — Prompt patterns: few-shot examples + a context slot.

No model call, no API key needed: `prompt.invoke(...)` only FILLS the
template. This lets you inspect exactly what the model will see.
"""

from langchain_core.prompts import ChatPromptTemplate

# A prompt with:
#  - a system instruction
#  - a few-shot example (a human question + the ideal ai answer)
#  - a final human turn that has TWO slots: {context} and {question}
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a support assistant. Answer ONLY from the context. Be concise."),
        # few-shot example: shows the model the style/format we want
        ("human", "What is the refund window?"),
        ("ai", "The refund window is 30 days from the date of purchase."),
        # the real query, with a slot reserved for retrieved docs
        ("human", "Context:\n{context}\n\nQuestion: {question}"),
    ]
)

# .invoke() fills the template. NO network call happens here.
rendered = prompt.invoke(
    {
        "context": "Our policy: items may be returned within 30 days of purchase for a full refund.",
        "question": "How long do I have to return an item?",
    }
)

print("=== Rendered messages the model would receive ===\n")
for msg in rendered.to_messages():
    print(f"[{msg.type.upper()}] {msg.content}\n")
