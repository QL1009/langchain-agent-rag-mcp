# LangChain Agent RAG MCP

这是一个分层演进的本地项目，核心依赖关系如下：

```text
retrieval_pipeline.py
  ├─ rag_cli.py
  └─ project_agent.py
        └─ project_mcp_server.py
```

测试文件分别对应各自模块：

```text
test_retrieval_pipeline.py  -> retrieval_pipeline.py
test_project_agent.py       -> project_agent.py
test_project_mcp_server.py  -> project_mcp_server.py
```

## 文件说明

- `src/retrieval_pipeline.py`：RAG 检索与回答的基础实现
- `src/rag_cli.py`：RAG 命令行入口
- `src/project_agent.py`：Agent 工具层，封装知识检索、项目概览和文档索引
- `src/project_mcp_server.py`：MCP 服务层，把 Agent 工具暴露给外部客户端
- `src/test_retrieval_pipeline.py`：检索层测试
- `src/test_project_agent.py`：Agent 层测试
- `src/test_project_mcp_server.py`：MCP 层 smoke test

## 环境准备

```powershell
python -m venv agents
agents\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## 配置

复制 `.env.example` 为 `.env`，再填写 OpenAI 兼容接口配置。

如果使用代理或中转站，把 `OPENAI_BASE_URL` 改成实际地址。

## 运行

RAG 命令行：

```powershell
python -m src.rag_cli --question "这个项目现在支持什么？"
```

Agent 入口：

```powershell
python -m src.project_agent --question "这个项目现在支持什么？"
```

MCP 服务：

```powershell
python -m src.project_mcp_server
```

## 测试

先测检索层：

```powershell
python -m src.test_retrieval_pipeline
```

再测 Agent 层：

```powershell
python -m src.test_project_agent
```

最后测 MCP 层：

```powershell
python -m src.test_project_mcp_server
```

## 依赖关系说明

- `retrieval_pipeline.py` 负责读取 `data/laser_tracker_docs/`，构建向量库和问答链。
- `rag_cli.py` 只负责把命令行参数交给 `retrieval_pipeline.py`。
- `project_agent.py` 复用 `retrieval_pipeline.py` 的检索能力，再封装成三个可调用工具。
- `project_mcp_server.py` 直接复用 `project_agent.py` 暴露的工具函数，对外提供 MCP 服务。
- `test_*` 文件各自只验证对应层，便于单独定位问题。

## 注意事项

- `models/` 不要提交到 Git。
- `.env` 只保留在本地，不要推到远端。
- MCP 服务是 `stdio` 协议，启动后不要手动在终端里输入内容。
