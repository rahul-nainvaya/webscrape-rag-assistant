"""Embeddings, FAISS vector store, and the LangChain RAG chain (LCEL)."""
from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.config import model_names, provider

load_dotenv()

INDEX_DIR = Path(__file__).resolve().parent.parent / "data" / "faiss_index"

PROMPT = ChatPromptTemplate.from_template(
    """Answer the question using only the context below.
If the answer is not in the context, say you don't know.
Mention the source URL(s) you used.

Context:
{context}

Question: {question}
"""
)


def _embeddings():
    model = model_names()["embedding"]
    if provider() == "ollama":
        from langchain_ollama import OllamaEmbeddings
        return OllamaEmbeddings(model=model)
    from langchain_openai import OpenAIEmbeddings
    return OpenAIEmbeddings(model=model)


def _llm():
    model = model_names()["chat"]
    if provider() == "ollama":
        from langchain_ollama import ChatOllama
        return ChatOllama(model=model, temperature=0)
    from langchain_openai import ChatOpenAI
    return ChatOpenAI(model=model, temperature=0)


def build_index(pages: list[tuple[str, str]]) -> int:
    """pages = [(url, text), ...]. Returns the number of chunks indexed."""
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    documents: list[Document] = []
    for url, text in pages:
        for chunk in splitter.split_text(text):
            documents.append(Document(page_content=chunk, metadata={"source": url}))

    if not documents:
        raise ValueError("No text found to index. Check the URLs and try again.")

    store = FAISS.from_documents(documents, _embeddings())
    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    store.save_local(str(INDEX_DIR))
    return len(documents)


def _format_docs(documents: list[Document]) -> str:
    return "\n\n".join(
        f"[{doc.metadata.get('source', 'unknown')}]\n{doc.page_content}" for doc in documents
    )


def ask(question: str) -> str:
    if not INDEX_DIR.exists():
        raise FileNotFoundError("No index found. Run `python app.py ingest <url>` first.")

    store = FAISS.load_local(
        str(INDEX_DIR), _embeddings(), allow_dangerous_deserialization=True
    )
    retriever = store.as_retriever(search_kwargs={"k": 4})
    llm = _llm()

    chain = (
        {"context": retriever | _format_docs, "question": RunnablePassthrough()}
        | PROMPT
        | llm
        | StrOutputParser()
    )
    return chain.invoke(question)
