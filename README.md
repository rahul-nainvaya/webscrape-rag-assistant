# WebScrape RAG Assistant

A beginner-friendly LangChain portfolio project by Rahul: scrape web pages with Python, split the text into chunks, embed the chunks into a FAISS vector store, and answer questions about the pages with sources using a LangChain (LCEL) RAG chain.

It builds directly on 5 years of Python development and web scraping/crawling experience, and is a first hands-on LangChain project.

## What it does

1. **Scrape** — fetch one or more URLs with `requests` + BeautifulSoup and extract clean text.
2. **Chunk** — split text into overlapping chunks with LangChain's `RecursiveCharacterTextSplitter`.
3. **Embed & store** — create embeddings (free local Ollama by default, or OpenAI) and save them in a local FAISS index.
4. **Ask** — retrieve the most relevant chunks and generate an answer with source URLs using a LangChain chain.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # defaults to free local Ollama, no API key
```

**Free local setup (recommended first run):** install [Ollama](https://ollama.com), then:

```bash
ollama pull llama3.2
ollama pull nomic-embed-text
```

Prefer OpenAI? Set `LLM_PROVIDER=openai` in `.env` and add your OpenAI API key. Note: if you switch provider, re-run `ingest` — the FAISS index must be rebuilt with the new embedding model.

## Usage

```bash
python app.py ingest https://example.com https://www.python.org/about/
python app.py ask "What is this page about?"
```

## Project structure

```
app.py              CLI: ingest / ask commands
src/scraper.py      URL fetching and text extraction
src/chunking.py     Pure-Python text chunking helpers (unit-tested)
src/rag.py          Embeddings, FAISS store, and the LangChain RAG chain
tests/              Unit tests that run without an API key
LEARNING_PLAN.md    7-day plan to understand and extend this project
```

## Concepts covered

- Document loaders and text splitters
- Embeddings and vector stores (FAISS)
- Retrievers and similarity search
- Prompt templates and LCEL chains (`prompt | llm | parser`)
- Answering with citations/sources

## Next steps

- Add PDF ingestion
- Add a FastAPI endpoint (`/ask`)
- Add chat history / conversational retrieval
- Deploy with Docker
