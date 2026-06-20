from __future__ import annotations

from unittest.mock import patch

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from pydantic import Field

from src import project_agent
from src.project_agent import build_tool_specs, build_tools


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
            tool_name = "project_notes_index"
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
        "project_notes_index",
    ]


def test_tools_have_constraints_and_fallbacks() -> None:
    tools = {tool.name: tool for tool in build_tools()}

    summary = tools["project_summary"].invoke({})
    notes_index = tools["project_notes_index"].invoke({})

    assert "Phase 4" in summary
    assert "README" in summary
    assert "README.md" in notes_index
    assert "agent.md" in notes_index

    with patch.object(project_agent, "retrieve_knowledge_base", side_effect=RuntimeError("boom")):
        kb = tools["knowledge_base_search"].invoke({"question": "这个项目现在支持什么？"})
    assert "knowledge_base_search 调用失败" in kb

    with patch.object(project_agent, "retrieve_knowledge_base", lambda question: f"hit:{question}"):
        kb_ok = tools["knowledge_base_search"].invoke({"question": "这个项目现在支持什么？"})
    assert kb_ok == "hit:这个项目现在支持什么？"

    invalid = tools["knowledge_base_search"].invoke({"question": "   "})
    assert "knowledge_base_search 调用失败" in invalid


def test_real_agent_routes_to_different_tools() -> None:
    model = RoutingFakeChatModel()
    object.__setattr__(model, "bind_tools", lambda tools, **kwargs: model)

    with patch.object(project_agent, "build_chat_model", lambda: model):
        summary_output = project_agent.run_agent("请给我这个项目的总结")
        notes_output = project_agent.run_agent("列出项目文档目录")

    assert "project_summary" in summary_output
    assert "project_notes_index" in notes_output
    assert model.selected_tools == ["project_summary", "project_notes_index"]


def main() -> None:
    test_build_tool_specs_includes_first_batch()
    test_tools_have_constraints_and_fallbacks()
    test_real_agent_routes_to_different_tools()
    print("project_agent smoke test passed")


if __name__ == "__main__":
    main()
