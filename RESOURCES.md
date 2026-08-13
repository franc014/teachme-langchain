# LangChain Resources

Curated, high-trust sources for this workspace. Knowledge for lessons is drawn from here, not from memory. Wisdom comes from the communities listed below.

## Knowledge

- [LangChain Official Docs (Python)](https://docs.langchain.com/oss/python/langchain)
  The canonical reference. Use for: the current `create_agent` API, tool-calling, middleware, and the agent loop mental model. Start here for anything version-sensitive.

- [LangChain Python API Reference](https://python.langchain.com/api_reference/langchain/index.html)
  Generated API docs for every module (`langchain-core`, `langchain`, `langchain-openai`, etc.). Use for: exact method signatures and import paths when writing code.

- [LCEL Complete Guide (2026)](https://devops.gheware.com/blog/posts/langchain-expression-language-lcel-guide-2026.html)
  Clear, current explanation of the pipe (`|`) composition model. Use for: building chains, understanding `Runnable`, fallbacks, parallel execution. Note: LCEL is the standard; `LLMChain`/`SequentialChain` are deprecated.

- [LangChain Architecture Analysis (martianlee, 2026-03)](https://martianlee.github.io/posts/2026-03-13-langchain-architecture)
  Deep dive into package structure (`langchain-core` v1.2.18, `langchain` v1.2.12, partner packages) and the Runnable interface. Use for: understanding *why* the ecosystem is split into packages and how things fit together.

- [Tool Calling with LangChain (LangChain blog, 2026-04)](https://www.langchain.com/blog/tool-calling-with-langchain)
  Official post on standardized tool calling across OpenAI/Anthropic/Gemini. Use for: the `@tool` decorator, `bind_tools`, and the `tool_calls → ToolMessage` flow.

- [LangChain Tutorial 2026 (TokenMix)](https://tokenmix.ai/blog/langchain-tutorial-2026)
  End-to-end walkthrough: first chain → RAG → agents. Use for: a structured reading path and the "seven core concepts" map.

- [ChatGoogleGenerativeAI integration (LangChain docs)](https://docs.langchain.com/oss/python/integrations/chat/google_generative_ai)
  Official docs for using Gemini with LangChain. Use for: `ChatGoogleGenerativeAI`, `GOOGLE_API_KEY`, model IDs, and the Gemini Developer API vs Vertex AI choice. Our project uses the Gemini Developer API (API key).

- [Gemini API free tier (2026)](https://ai.google.dev/gemini-api/docs/billing)
  Google's pricing/billing page. Use for: confirming which models are free-of-charge (Gemini 2.5 Flash/Flash-Lite/Pro as of 2026) and quota limits. Note: Gemini 2.0 Flash was deprecated Mar 2026 — avoid tutorials recommending it.

- [JetBrains PyCharm LangChain Tutorial (2026)](https://blog.jetbrains.com/pycharm/2026/02/langchain-tutorial-2026)
  Practical agent + RAG example (FAISS doc search tool). Use for: a concrete support/QA-style assistant pattern that matches this mission.

## Wisdom (Communities)

- [r/LangChain](https://reddit.com/r/LangChain)
  Largest LangChain subreddit. Use for: troubleshooting, sharing patterns, real-world agent builds. Skim before asking — most beginner issues are answered.

- [LangChain Discord](https://discord.gg/langchain)
  Official community with active maintainers. Use for: fast answers on API questions and early access to release notes.

- [LangChain GitHub Discussions](https://github.com/langchain-ai/langchain/discussions)
  Use for: feature requests, design questions, and seeing how others architect agents.

## Notes / preferences

- User is **Python-only** for this workspace and has "some coding" experience. Favor concrete, runnable examples over abstract theory.
- User needs environment setup help — see lesson 0001 and the setup cheat sheet in `reference/`.

## Gaps

- No curated resource yet on **evaluation / testing of agents** (LangSmith, RAGAS). Will add once fundamentals are covered.
- No resource yet comparing **OpenAI vs Anthropic vs local (Ollama)** cost/quality for a support assistant. Worth a focused search later.
