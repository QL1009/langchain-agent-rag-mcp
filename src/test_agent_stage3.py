from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import patch

<<<<<<< HEAD
from langchain.agents import create_agent
=======
>>>>>>> 9c9be64 (已完成第三步的工具接入)
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from pydantic import Field

from src import agent_stage3
from src.agent_stage3 import build_tool_specs, build_tools
<<<<<<< HEAD
from src.rag_stage2 import format_context, get_retrieval_config, load_source_documents
=======
>>>>>>> 9c9be64 (已完成第三步的工具接入)


class RoutingFakeChatModel(BaseChatModel):
    selected_tools: list[str] = Field(default_factory=list)

    @property
    def _llm_type(self) -> str:
        return "routing-fake-chat-model"

    def bind_tools(self, tools, **kwargs):
        object.__setattr__(self, "_bound_tools", {tool.name: tool for tool in tools})
        return self

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        latest_tool_message = next((m for m in reversed(messages) if isinstance(m, ToolMessage)), None)
        if latest_tool_message is not None:
            msg = AIMessage(content=f"final:{latest_tool_message.name}:{latest_tool_message.content}")
            return ChatResult(generations=[ChatGeneration(message=msg)])

        latest_human = next((m for m in reversed(messages) if isinstance(m, HumanMessage)), None)
        question = latest_human.content if latest_human else ""
        if "文档" in question or "目录" in question:
<<<<<<< HEAD
            tool_name = "sample_docs_index"
=======
            tool_name = "project_notes_index"
>>>>>>> 9c9be64 (已完成第三步的工具接入)
            args = {}
        elif "总结" in question or "概览" in question or "阶段" in question:
            tool_name = "project_summary"
            args = {}
        else:
            tool_name = "knowledge_base_search"
            args = {"question": question}

        self.selected_tools.append(tool_name)
        msg = AIMessage(
            content="",
            tool_calls=[
                {
                    "name": tool_name,
                    "args": args,
                    "id": f"call_{len(self.selected_tools)}",
                    "type": "tool_call",
                }
            ],
        )
        return ChatResult(generations=[ChatGeneration(message=msg)])


def test_build_tool_specs_includes_first_batch() -> None:
    specs = build_tool_specs()
    names = [spec.name for spec in specs]
    assert names == [
        "knowledge_base_search",
        "project_summary",
<<<<<<< HEAD
        "sample_docs_index",
    ]


def test_load_source_documents_finds_samples() -> None:
    docs = load_source_documents()
    assert len(docs) >= 1
    assert all("source" in doc for doc in docs)


def test_format_context_uses_sources() -> None:
    context = format_context([(SimpleNamespace(metadata={"source": "demo.md"}, page_content="hello"), 0.9)])
    assert "demo.md" in context
    assert "hello" in context


def test_get_retrieval_config_reads_env() -> None:
    with patch.dict("os.environ", {"RAG_TOP_K": "7", "RAG_MIN_SCORE": "0.45"}, clear=False):
        assert get_retrieval_config() == (7, 0.45)


=======
        "project_notes_index",
    ]


>>>>>>> 9c9be64 (已完成第三步的工具接入)
def test_tools_have_constraints_and_fallbacks() -> None:
    tools = {tool.name: tool for tool in build_tools()}

    summary = tools["project_summary"].invoke({})
<<<<<<< HEAD
    docs_index = tools["sample_docs_index"].invoke({})

    assert "Phase 3" in summary
    assert "agents" in summary
    assert "project_overview.md" in docs_index
=======
    notes_index = tools["project_notes_index"].invoke({})

    assert "Phase 4" in summary
    assert "README" in summary
    assert "README.md" in notes_index
    assert "agent.md" in notes_index
>>>>>>> 9c9be64 (已完成第三步的工具接入)

    with patch.object(agent_stage3, "retrieve_knowledge_base", side_effect=RuntimeError("boom")):
        kb = tools["knowledge_base_search"].invoke({"question": "这个项目现在支持什么？"})
    assert "knowledge_base_search 调用失败" in kb

    with patch.object(agent_stage3, "retrieve_knowledge_base", lambda question: f"hit:{question}"):
        kb_ok = tools["knowledge_base_search"].invoke({"question": "这个项目现在支持什么？"})
    assert kb_ok == "hit:这个项目现在支持什么？"

    invalid = tools["knowledge_base_search"].invoke({"question": "   "})
    assert "knowledge_base_search 调用失败" in invalid


def test_real_agent_routes_to_different_tools() -> None:
    model = RoutingFakeChatModel()
    object.__setattr__(model, "bind_tools", lambda tools, **kwargs: model)

    with patch.object(agent_stage3, "build_chat_model", lambda: model):
        summary_output = agent_stage3.run_agent("请给我这个项目的总结")
<<<<<<< HEAD
        docs_output = agent_stage3.run_agent("列出示例文档目录")

    assert "project_summary" in summary_output
    assert "sample_docs_index" in docs_output
    assert model.selected_tools == ["project_summary", "sample_docs_index"]
=======
        notes_output = agent_stage3.run_agent("列出主文档目录")

    assert "project_summary" in summary_output
    assert "project_notes_index" in notes_output
    assert model.selected_tools == ["project_summary", "project_notes_index"]
>>>>>>> 9c9be64 (已完成第三步的工具接入)


def main() -> None:
    test_build_tool_specs_includes_first_batch()
<<<<<<< HEAD
    test_load_source_documents_finds_samples()
    test_format_context_uses_sources()
    test_get_retrieval_config_reads_env()
=======
>>>>>>> 9c9be64 (已完成第三步的工具接入)
    test_tools_have_constraints_and_fallbacks()
    test_real_agent_routes_to_different_tools()
    print("agent_stage3 smoke test passed")


if __name__ == "__main__":
    main()
