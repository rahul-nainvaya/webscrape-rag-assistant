import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.chunking import chunk_text


def test_empty_text_returns_no_chunks():
    assert chunk_text("   ") == []


def test_short_text_is_one_chunk():
    assert chunk_text("hello world") == ["hello world"]


def test_long_text_splits_with_overlap():
    text = "a" * 2500
    chunks = chunk_text(text, chunk_size=1000, overlap=150)
    assert len(chunks) >= 3
    assert all(len(chunk) <= 1000 for chunk in chunks)


def test_invalid_overlap_raises():
    try:
        chunk_text("hello", chunk_size=100, overlap=100)
    except ValueError:
        return
    raise AssertionError("expected ValueError")
