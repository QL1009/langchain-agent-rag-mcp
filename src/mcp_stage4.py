from __future__ import annotations

import argparse

from src.agent_stage3 import (
    knowledge_base_search_text,
    project_notes_index_text,
    project_summary_text,
)

try:
    from mcp.server.fastmcp import FastMCP
except ImportError as exc:  # pragma: no cover - depends on local env
    raise RuntimeError("请先安装 mcp 依赖后再使用 Phase 4 MCP 服务。") from exc


def build_mcp_server(*, host: str = "127.0.0.1", port: int = 8000) -> FastMCP:
    server = FastMCP(
        name="langchain-agent-rag-mcp",
        instructions="Expose the project knowledge tools over MCP.",
        log_level="INFO",
        host=host,
        port=port,
    )

    @server.tool(
        name="knowledge_base_search",
        description="Search the project knowledge base built from README and agent notes.",
    )
    def knowledge_base_search(question: str) -> str:
        """Input: question string up to 2000 characters. Output: source-backed context or a Chinese fallback."""
        try:
            return knowledge_base_search_text(question)
        except Exception as exc:
            return f"【knowledge_base_search 调用失败】{exc}"

    @server.tool(
        name="project_summary",
        description="Summarize the current project status, phase, and environment.",
    )
    def project_summary() -> str:
        """Input: none. Output: project phase, environment, and progress summary or a Chinese fallback."""
        try:
            return project_summary_text()
        except Exception as exc:
            return f"【project_summary 调用失败】{exc}"

    @server.tool(
        name="project_notes_index",
        description="List the main Markdown files in the project and show short previews.",
    )
    def project_notes_index(limit: int = 10) -> str:
        """Input: optional limit between 1 and 20. Output: document list and previews or a Chinese fallback."""
        try:
            if not isinstance(limit, int):
                raise ValueError("limit 必须是整数。")
            if limit <= 0:
                raise ValueError("limit 必须大于 0。")
            if limit > 20:
                raise ValueError("limit 不能大于 20。")

            lines = project_notes_index_text().splitlines()
            return "\n".join(lines[:limit]) if lines else "【project_notes_index】没有可展示的 Markdown 文件。"
        except Exception as exc:
            return f"【project_notes_index 调用失败】{exc}"

    return server


def main() -> None:
    parser = argparse.ArgumentParser(description="Phase 4 MCP server")
    parser.add_argument(
        "--transport",
        choices=["stdio", "streamable-http", "sse"],
        default="stdio",
        help="stdio is for MCP clients; HTTP transports are easier to observe in a terminal.",
    )
    parser.add_argument("--host", default="127.0.0.1", help="Host for HTTP transports.")
    parser.add_argument("--port", type=int, default=8000, help="Port for HTTP transports.")
    args = parser.parse_args()

    server = build_mcp_server(host=args.host, port=args.port)
    if args.transport == "stdio":
        server.run(transport="stdio")
        return

    server.run(transport=args.transport)


if __name__ == "__main__":
    main()
