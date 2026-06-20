from __future__ import annotations

import argparse
import os
from functools import lru_cache
from pathlib import Path
from typing import Iterable

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover - optional in tests
    def load_dotenv(*args, **kwargs):  # type: ignore[no-redef]
        return False


ROOT = Path(__file__).resolve().parents[1]
<<<<<<< HEAD
DOCS_DIR = ROOT / "data" / "sample_docs"
=======
DOCS_DIR = ROOT / "data" / "laser_tracker_docs"
>>>>>>> 9c9be64 (已完成第三步的工具接入)
MODEL_DIR = ROOT / "models" / "m3e-base"


def _require_langchain_runtime():
    try:
        from langchain_community.vectorstores import FAISS
        from langchain_core.output_parsers import StrOutputParser
        from langchain_core.prompts import ChatPromptTemplate
        from langchain_core.runnables import RunnableLambda
        from langchain_huggingface import HuggingFaceEmbeddings
        from langchain_openai import ChatOpenAI
        from langchain_text_splitters import RecursiveCharacterTextSplitter
    except ImportError as exc:  # pragma: no cover - depends on local env
        raise RuntimeError(
            "请先安装 requirements.txt 中的 LangChain 依赖，再运行 RAG/Agent 入口。"
        ) from exc

    return {
        "FAISS": FAISS,
        "StrOutputParser": StrOutputParser,
        "ChatPromptTemplate": ChatPromptTemplate,
        "RunnableLambda": RunnableLambda,
        "HuggingFaceEmbeddings": HuggingFaceEmbeddings,
        "ChatOpenAI": ChatOpenAI,
        "RecursiveCharacterTextSplitter": RecursiveCharacterTextSplitter,
    }


@lru_cache(maxsize=1)
def load_source_documents() -> list[dict[str, str]]:
    documents: list[dict[str, str]] = []
    for path in sorted(DOCS_DIR.glob("*.md")):
        content = path.read_text(encoding="utf-8")
        documents.append({"page_content": content, "source": path.name})
    return documents


def build_embeddings():
    deps = _require_langchain_runtime()
    if not MODEL_DIR.exists():
        raise RuntimeError(f"本地模型目录不存在: {MODEL_DIR}")

    device = os.getenv("HF_EMBEDDING_DEVICE", "cpu").strip().lower()
    if device not in {"cpu", "cuda", "mps"}:
        device = "cpu"

    return deps["HuggingFaceEmbeddings"](
        model_name=str(MODEL_DIR),
        model_kwargs={"device": device},
        encode_kwargs={"normalize_embeddings": True},
    )


@lru_cache(maxsize=1)
def build_vectorstore():
    deps = _require_langchain_runtime()
    documents = load_source_documents()
    if not documents:
<<<<<<< HEAD
        raise RuntimeError(f"没有找到示例文档，请先确认 {DOCS_DIR} 下存在 .md 文件。")
=======
        raise RuntimeError(f"没有找到测试文档，请先确认 {DOCS_DIR} 下存在 .md 文件。")
>>>>>>> 9c9be64 (已完成第三步的工具接入)

    from langchain_core.documents import Document

    splitter = deps["RecursiveCharacterTextSplitter"](chunk_size=500, chunk_overlap=100)
    chunks = [
        Document(page_content=item["page_content"], metadata={"source": item["source"]})
        for item in documents
    ]
    split_chunks = splitter.split_documents(chunks)
    embeddings = build_embeddings()
    return deps["FAISS"].from_documents(split_chunks, embeddings)


def build_chat_model():
    deps = _require_langchain_runtime()
    kwargs = {
        "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        "temperature": 0,
        "api_key": os.getenv("OPENAI_API_KEY"),
    }
    base_url = os.getenv("OPENAI_BASE_URL")
    if base_url:
        kwargs["base_url"] = base_url
    return deps["ChatOpenAI"](**kwargs)


def get_retrieval_config() -> tuple[int, float]:
    return int(os.getenv("RAG_TOP_K", "4")), float(os.getenv("RAG_MIN_SCORE", "0.30"))


def retrieve_with_scores(vectorstore, question: str, top_k: int, min_score: float):
    results = vectorstore.similarity_search_with_relevance_scores(question, k=top_k)
    return [(doc, score) for doc, score in results if score >= min_score]


def format_context(items: Iterable[tuple[object, float]]) -> str:
    blocks = []
    for index, (doc, score) in enumerate(items, start=1):
        source = getattr(doc, "metadata", {}).get("source", "unknown")
        page_content = getattr(doc, "page_content", "")
        blocks.append(f"【{index}】source: {source} | score: {score:.3f}\n{page_content}")
    return "\n\n".join(blocks)


def retrieve_knowledge_base(question: str) -> str:
    vectorstore = build_vectorstore()
    top_k, min_score = get_retrieval_config()
    retrieved = retrieve_with_scores(vectorstore, question, top_k=top_k, min_score=min_score)
    if not retrieved:
        return "（未检索到足够相关的资料）"
    return format_context(retrieved)


def build_answer_chain():
    deps = _require_langchain_runtime()
    llm = build_chat_model()

    prompt = deps["ChatPromptTemplate"].from_template(
        """你是一个中文知识库助手。只允许根据资料回答。
资料:
{context}

问题:
{question}

要求:
1. 优先使用资料中的信息，不要编造。
2. 如果资料不足，明确说“根据当前资料无法确定”。
3. 回答后追加“引用：”并列出用到的 source 名称。
4. 简洁回答。"""
    )

    def retrieval_step(question: str) -> dict[str, str]:
        context = retrieve_knowledge_base(question)
        return {"context": context, "question": question}

    return deps["RunnableLambda"](retrieval_step) | prompt | llm | deps["StrOutputParser"]()


def main() -> None:
    load_dotenv()

    parser = argparse.ArgumentParser(description="第二阶段 RAG 示例")
    parser.add_argument("--question", required=True, help="要提问的问题")
    args = parser.parse_args()

    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("请先设置 OPENAI_API_KEY。")

    answer_chain = build_answer_chain()
    print(answer_chain.invoke(args.question))


if __name__ == "__main__":
    main()
