# Project Agent Notes

## Current Structure

- `src/retrieval_pipeline.py`: RAG retrieval and answer generation
- `src/rag_cli.py`: command-line entry for RAG
- `src/project_agent.py`: agent tool layer
- `src/project_mcp_server.py`: MCP server layer

## Data Sources

- `data/laser_tracker_docs/`: primary knowledge base docs
- `README.md`: project usage, dependency, and test guide
- `agent.md`: implementation notes and current status

## Current Flow

```text
retrieval_pipeline.py
  ├─ rag_cli.py
  └─ project_agent.py
        └─ project_mcp_server.py
```

## Tool Set

- `knowledge_base_search`
- `project_summary`
- `project_notes_index`

## Test Commands

```powershell
python -m src.test_retrieval_pipeline
python -m src.test_project_agent
python -m src.test_project_mcp_server
```

## Run Commands

```powershell
python -m src.rag_cli --question "这个项目现在支持什么？"
python -m src.project_agent --question "这个项目现在支持什么？"
python -m src.project_mcp_server
```

## MCP Notes

- `project_mcp_server.py` uses `stdio` by default for Codex and other MCP clients.
- Do not type directly into the server terminal when `stdio` mode is running.
- If you need a visible terminal service for debugging, use the HTTP transport mode instead.

## Maintenance Notes

- Keep `.env` local only.
- Do not commit `models/`.
- When adding new docs, place them under `data/laser_tracker_docs/` and update tests if the previews matter.
