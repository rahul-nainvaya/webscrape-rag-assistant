"""CLI for the WebScrape RAG Assistant.

Examples:
    python app.py ingest https://example.com
    python app.py ask "What is this page about?"
"""
from __future__ import annotations

import argparse
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="WebScrape RAG Assistant")
    subparsers = parser.add_subparsers(dest="command", required=True)

    ingest_parser = subparsers.add_parser("ingest", help="Scrape URLs and build the index")
    ingest_parser.add_argument("urls", nargs="+", help="One or more URLs to scrape")

    ask_parser = subparsers.add_parser("ask", help="Ask a question about indexed pages")
    ask_parser.add_argument("question", help="Your question")

    args = parser.parse_args()

    if args.command == "ingest":
        from src.rag import build_index
        from src.scraper import fetch_page_text

        pages = []
        for url in args.urls:
            print(f"Scraping {url} ...")
            pages.append((url, fetch_page_text(url)))
        count = build_index(pages)
        print(f"Indexed {count} chunks from {len(pages)} page(s).")
        return 0

    if args.command == "ask":
        from src.rag import ask

        print(ask(args.question))
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
