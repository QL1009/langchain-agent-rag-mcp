from __future__ import annotations

from src.rag_stage2 import build_vectorstore, load_source_documents


def main() -> None:
    docs = load_source_documents()
    print(f"loaded_docs={len(docs)}")

    vectorstore = build_vectorstore()
    query = "这个项目现在支持什么？"
    results = vectorstore.similarity_search_with_relevance_scores(query, k=3)

    print(f"retrieved={len(results)}")
    for idx, (doc, score) in enumerate(results, start=1):
        source = doc.metadata.get("source", "unknown")
        preview = doc.page_content[:120].replace("\n", " ")
        print(f"{idx}. score={score:.3f} source={source} preview={preview}")


if __name__ == "__main__":
    main()
