from __future__ import annotations

import asyncio
from unittest.mock import patch

from src.project_mcp_server import build_mcp_server


def _first_text(result) -> str:
    content_blocks = result[0]
    first_block = content_blocks[0]
    return getattr(first_block, "text", str(first_block))


async def _run_smoke() -> None:
    server = build_mcp_server()
    tools = await server.list_tools()
    tool_names = [tool.name for tool in tools]

    assert tool_names == [
        "knowledge_base_search",
        "project_summary",
        "project_notes_index",
    ]

    summary = await server.call_tool("project_summary", {})
    notes = await server.call_tool("project_notes_index", {"limit": 2})

    assert "Phase 4" in _first_text(summary)
    assert "README.md" in _first_text(notes)

    with patch("src.project_mcp_server.knowledge_base_search_text", lambda question: f"hit:{question}"):
        kb = await server.call_tool("knowledge_base_search", {"question": "这个项目现在支持什么？"})
    assert _first_text(kb) == "hit:这个项目现在支持什么？"


async def _run_validation() -> None:
    server = build_mcp_server()

    bad = await server.call_tool("project_notes_index", {"limit": 0})
    assert "调用失败" in _first_text(bad)


def main() -> None:
    asyncio.run(_run_smoke())
    asyncio.run(_run_validation())
    print("project_mcp_server smoke test passed")


if __name__ == "__main__":
    main()
