# Provider choice: Gemini (not OpenAI)

Established 2026-08-12. The user opted to use **Google Gemini** instead of OpenAI for the support/QA assistant.

**Decision:** Use `langchain-google-genai` (`ChatGoogleGenerativeAI`, model `gemini-2.5-flash`) with a free-tier `GOOGLE_API_KEY` from Google AI Studio. Lesson 0001 and `project/main.py` were updated accordingly.

**Why it matters:** Keeps the project free to start and on a single provider. It also pins an important future choice: when we add RAG, embeddings should come from the same provider (`GoogleGenerativeAIEmbeddings`) to avoid juggling two keys.

**Environment note:** On this Mac, `cryptography` (a transitive dep) builds from source and needs OpenSSL. Building succeeds only after `export OPENSSL_DIR=/usr/local/Cellar/openssl@3/3.6.1`. Recorded in NOTES.md so future installs don't stall.
