from __future__ import annotations

import argparse
import os
from dataclasses import dataclass
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover - optional in tests

    def load_dotenv(*args, **kwargs):  # type: ignore[no-redef]
        return False

from src.rag_stage2 import build_chat_model, retrieve_knowledge_base


ROOT = Path(__file__).resolve().parents[1]
README_PATH = ROOT / "README.md"
AGENT_PATH = ROOT / "agent.md"
<<<<<<< HEAD
SAMPLE_DOCS_DIR = ROOT / "data" / "sample_docs"
=======
TEST_DOCS_DIR = ROOT / "data" / "laser_tracker_docs"
>>>>>>> 9c9be64 (已完成第三步的工具接入)
MAX_QUESTION_CHARS = 2000


@dataclass(frozen=True)
class ToolSpec:
    name: str
    description: str
    input_contract: str
    output_contract: str


@dataclass(frozen=True)
class AgentBundle:
    mode: str
    executor: object


def build_tool_specs() -> list[ToolSpec]:
    return [
        ToolSpec(
            name="knowledge_base_search",
<<<<<<< HEAD
            description="Search the local project knowledge base and return source-backed context.",
            input_contract="输入：question，非空字符串，长度不超过 2000 字符。",
            output_contract="输出：检索到的资料上下文，失败时返回中文兜底信息。",
=======
            description="Search the project knowledge base built from the laser tracker test documents.",
            input_contract="输入：question，非空字符串，长度不超过 2000 字符。",
            output_contract="输出：资料上下文，失败时返回中文兜底信息。",
>>>>>>> 9c9be64 (已完成第三步的工具接入)
        ),
        ToolSpec(
            name="project_summary",
            description="Summarize the current project status, phase, and environment.",
            input_contract="输入：无。",
            output_contract="输出：项目阶段、环境和进展摘要，失败时返回中文兜底信息。",
        ),
        ToolSpec(
<<<<<<< HEAD
            name="sample_docs_index",
            description="List sample markdown documents in the project and show short previews.",
            input_contract="输入：无。",
            output_contract="输出：示例文档清单和预览，失败时返回中文兜底信息。",
=======
            name="project_notes_index",
            description="List the main Markdown notes used by the project and show short previews.",
            input_contract="输入：无。",
            output_contract="输出：主 Markdown 文件清单和预览，失败时返回中文兜底信息。",
>>>>>>> 9c9be64 (已完成第三步的工具接入)
        ),
    ]


def _validate_question(question: str, tool_name: str) -> str:
    if not isinstance(question, str):
        raise ValueError(f"{tool_name} 只接受字符串输入。")

    normalized = question.strip()
    if not normalized:
        raise ValueError(f"{tool_name} 的 question 不能为空。")
    if len(normalized) > MAX_QUESTION_CHARS:
        raise ValueError(f"{tool_name} 的 question 不能超过 {MAX_QUESTION_CHARS} 个字符。")
    return normalized


def _safe_join(lines: list[str]) -> str:
    return "\n".join(line for line in lines if line)


<<<<<<< HEAD
=======
def _read_preview(path: Path) -> str:
    if not path.exists():
        return f"{path.name}: 文件不存在"
    lines = path.read_text(encoding="utf-8").strip().splitlines()
    preview = " ".join(lines[:2])[:120] if lines else ""
    return f"{path.name}: {preview}"


def knowledge_base_search_text(question: str) -> str:
    normalized = _validate_question(question, "knowledge_base_search")
    context = retrieve_knowledge_base(normalized)
    if not context.strip():
        return "【knowledge_base_search】未返回结果。"
    return context


def project_summary_text() -> str:
    parts: list[str] = [
        "项目当前处于 Phase 4，已完成 RAG、Agent 工具调用和 MCP 服务壳子。",
        "统一运行环境为 conda 的 agents，路径为 D:\\Pyenvs\\py310\\agents。",
    ]
    if README_PATH.exists():
        parts.append("README 已记录测试方法、MCP 启动方式和使用注意事项。")
    if AGENT_PATH.exists():
        parts.append("agent.md 已记录阶段规划、最新进展与工具说明。")
    return _safe_join(parts)


def project_notes_index_text() -> str:
    paths = [README_PATH, AGENT_PATH]
    if TEST_DOCS_DIR.exists():
        paths.extend(sorted(TEST_DOCS_DIR.glob("*.md")))
    items = [_read_preview(path) for path in paths]
    return "\n".join(items)


>>>>>>> 9c9be64 (已完成第三步的工具接入)
def build_tools():
    try:
        from langchain.tools import tool
    except ImportError:
        from langchain_core.tools import tool

    @tool("knowledge_base_search")
    def knowledge_base_search(question: str) -> str:
<<<<<<< HEAD
        """Search the local knowledge base for source-backed project information."""
        try:
            normalized = _validate_question(question, "knowledge_base_search")
            context = retrieve_knowledge_base(normalized)
            if not context.strip():
                return "【knowledge_base_search】未返回结果。"
            return context
=======
        """Search the project knowledge base built from README and agent notes."""
        try:
            return knowledge_base_search_text(question)
>>>>>>> 9c9be64 (已完成第三步的工具接入)
        except Exception as exc:
            return f"【knowledge_base_search 调用失败】{exc}"

    @tool("project_summary")
    def project_summary() -> str:
        """Summarize the current project progress and setup."""
        try:
<<<<<<< HEAD
            parts: list[str] = [
                "项目当前处于 Phase 3，已完成 RAG 与工具调用骨架。",
                "统一运行环境为 conda 的 agents，路径为 D:\\Pyenvs\\py310\\agents。",
            ]
            if README_PATH.exists():
                parts.append("README 已记录 Phase 3 入口与环境说明。")
            if AGENT_PATH.exists():
                parts.append("agent.md 已记录最新进展与阶段划分。")
            return _safe_join(parts)
        except Exception as exc:
            return f"【project_summary 调用失败】{exc}"

    @tool("sample_docs_index")
    def sample_docs_index() -> str:
        """List sample markdown documents and short previews."""
        try:
            if not SAMPLE_DOCS_DIR.exists():
                return "【sample_docs_index】未找到 sample_docs 目录。"

            items: list[str] = []
            for path in sorted(SAMPLE_DOCS_DIR.glob("*.md")):
                try:
                    lines = path.read_text(encoding="utf-8").strip().splitlines()
                    preview = " ".join(lines[:2])[:120] if lines else ""
                    items.append(f"{path.name}: {preview}")
                except Exception as exc:
                    items.append(f"{path.name}: 读取失败 - {exc}")

            return "\n".join(items) if items else "【sample_docs_index】sample_docs 目录下没有 markdown 文件。"
        except Exception as exc:
            return f"【sample_docs_index 调用失败】{exc}"

    return [knowledge_base_search, project_summary, sample_docs_index]
=======
            return project_summary_text()
        except Exception as exc:
            return f"【project_summary 调用失败】{exc}"

    @tool("project_notes_index")
    def project_notes_index() -> str:
        """List the main Markdown files and short previews."""
        try:
            return project_notes_index_text()
        except Exception as exc:
            return f"【project_notes_index 调用失败】{exc}"

    return [knowledge_base_search, project_summary, project_notes_index]
>>>>>>> 9c9be64 (已完成第三步的工具接入)


def build_agent_executor() -> AgentBundle:
    llm = build_chat_model()
    tools = build_tools()

    try:
        from langchain.agents import create_agent
    except ImportError:
        from langchain.agents import AgentExecutor, create_tool_calling_agent
        from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "你是一个项目助手。优先使用工具获取证据，回答要简洁并注明来源。",
                ),
                ("human", "{input}"),
                MessagesPlaceholder("agent_scratchpad"),
            ]
        )
        agent = create_tool_calling_agent(llm, tools, prompt)
        executor = AgentExecutor(
            agent=agent,
            tools=tools,
            verbose=os.getenv("AGENT_VERBOSE", "0") == "1",
            return_intermediate_steps=True,
            max_iterations=3,
        )
        return AgentBundle(mode="legacy", executor=executor)

    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt="你是一个项目助手。优先使用工具获取证据，回答要简洁并注明来源。",
    )
    return AgentBundle(mode="v1", executor=agent)


def _extract_text(result: object) -> str:
    if isinstance(result, str):
        return result
    if isinstance(result, dict):
        if "output" in result:
            return str(result["output"])
        messages = result.get("messages")
        if isinstance(messages, list) and messages:
            last = messages[-1]
            content = getattr(last, "content", None)
            if content is not None:
                return str(content)
            return str(last)
    return str(result)


def run_agent(question: str) -> str:
    normalized = _validate_question(question, "run_agent")
    bundle = build_agent_executor()
    if bundle.mode == "v1":
        result = bundle.executor.invoke({"messages": [{"role": "user", "content": normalized}]})
    else:
        result = bundle.executor.invoke({"input": normalized})
    return _extract_text(result)


def main() -> None:
    load_dotenv()

    parser = argparse.ArgumentParser(description="第三阶段 Agent 工具调用骨架")
    parser.add_argument("--question", required=True, help="要提问的问题")
    args = parser.parse_args()

    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("请先设置 OPENAI_API_KEY。")

    print(run_agent(args.question))


if __name__ == "__main__":
    main()
