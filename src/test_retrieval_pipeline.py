from __future__ import annotations

from src.retrieval_pipeline import format_context, get_retrieval_config, load_source_documents


def test_load_source_documents_finds_docs() -> None:
    docs = load_source_documents()
    assert len(docs) >= 1
    assert all("source" in doc for doc in docs)


def test_format_context_uses_sources() -> None:
    from types import SimpleNamespace

    context = format_context([(SimpleNamespace(metadata={"source": "demo.md"}, page_content="hello"), 0.9)])
    assert "demo.md" in context
    assert "hello" in context


def test_get_retrieval_config_reads_env() -> None:
    import os
    from unittest.mock import patch

    with patch.dict(os.environ, {"RAG_TOP_K": "7", "RAG_MIN_SCORE": "0.45"}, clear=False):
        assert get_retrieval_config() == (7, 0.45)


def main() -> None:
    test_load_source_documents_finds_docs()
    test_format_context_uses_sources()
    test_get_retrieval_config_reads_env()
    print("retrieval_pipeline smoke test passed")


if __name__ == "__main__":
    main()
