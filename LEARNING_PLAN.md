# 7-Day LangChain Learning Plan

Goal: understand this project well enough to explain it in an interview, then extend it.

- **Day 1 — Run it.** Create the venv, install requirements, use the free Ollama setup in the README, ingest a page, ask 5 questions.
- **Day 2 — Scraping.** Read `src/scraper.py`. Add retry/user-agent handling using scraping experience.
- **Day 3 — Chunking.** Read `src/chunking.py` and splitter settings in `src/rag.py`. Experiment with chunk_size/overlap.
- **Day 4 — Embeddings & FAISS.** Learn what an embedding is; inspect retrieved chunks.
- **Day 5 — The chain.** Trace the LCEL chain: retriever → prompt → LLM → parser.
- **Day 6 — Extend.** Add PDF ingestion or a FastAPI `/ask` endpoint.
- **Day 7 — Polish.** Write README notes, record a demo, add project to Naukri profile.
