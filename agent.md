# LangChain Agent Project

## 环境说明

<<<<<<< HEAD
当前项目统一使用 conda 创建的 `agents` 环境，实际位置为 `D:\Pyenvs\py310\agents`。
后续运行前请先执行：
=======
统一使用 conda 创建的 `agents` 环境，路径为 `D:\Pyenvs\py310\agents`。
>>>>>>> 9c9be64 (已完成第三步的工具接入)

```powershell
conda activate agents
```

## 项目目标
<<<<<<< HEAD
构建一个适合个人简历展示的 LangChain 项目，按阶段完成以下能力：

=======

构建一个适合个人简历展示的 LangChain 项目，按阶段完成以下能力：
>>>>>>> 9c9be64 (已完成第三步的工具接入)
1. 基础文档问答
2. RAG 检索增强问答
3. Agent 工具调用
4. MCP 工具接入
5. 简单前端与可部署版本

<<<<<<< HEAD
## 项目定位
这是一个面向个人知识管理与任务辅助的 AI Agent 项目。核心场景包括：

- 读取本地笔记、PDF、Markdown
- 基于知识库回答问题
- 调用工具完成搜索、总结、待办生成
- 统一对接外部能力，逐步扩展为可演示作品

## 技术栈约定

- 语言：Python
- 框架：LangChain
- 后端：FastAPI
- 检索：FAISS 或 Chroma
- 前端：先用命令行或 Streamlit，后续再决定
- 部署：Docker，后期再加

## 虚拟环境约定

固定使用 Python 虚拟环境：

- 环境名称：`agents`
- 创建位置：项目目录下
- 所有开发、运行、测试都在该环境中进行

建议命令：

```powershell
python -m venv agents
agents\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

## 阶段规划

### Phase 1
基础文档问答与最小 RAG 已完成。

### Phase 2
多文档检索、来源引用与兜底逻辑已完成。

### Phase 3
加入 Agent 工具调用，让模型能主动选择工具执行任务。

### Phase 4
把本地工具包装为 MCP 服务，扩展外部集成能力。

### Phase 5
完善界面、日志、评测与部署，形成简历可展示项目。

## 已完成内容

- 建立了项目目录与固定虚拟环境约定
- 完成了可运行的最小 RAG 示例
- 使用本地 `models/m3e-base` 作为 embedding 模型
- 聊天模型通过 OpenAI 兼容中转站调用
- 第二阶段 RAG 已具备多文档检索、来源引用与兜底逻辑

## 简历表达方向

- 设计并实现基于 LangChain 的个人知识助手
- 完成文档解析、向量检索与 RAG 回答链路
- 构建 Agent 工具调用机制，实现多步骤任务处理
- 接入 MCP 以统一外部工具能力
- 提供可演示、可扩展、可部署的项目结构

## 当前状态

Phase 2 已完成，下一步优先推进：

1. 更完整的 RAG 数据源接入
2. 检索来源引用与回答可追溯
3. Agent 工具调用骨架

### Phase 3 progress

- Added `src/agent_stage3.py` as the tool-calling skeleton.
- The next step is to add more tools, then wire MCP on top.

## 最新进展

- 已确认并记录 `agents` conda 虚拟环境位置：`D:\Pyenvs\py310\agents`
- 已完成 Phase 3 工具调用骨架，当前可正常运行并返回结果
- 后续开发统一以 `conda activate agents` 后的环境为准

## 第一批工具

- `knowledge_base_search`：基于本地 RAG 资料检索回答
- `project_summary`：输出项目当前阶段、环境和进展摘要
- `sample_docs_index`：列出示例文档并展示简短预览

## 测试方法

1. 先激活环境：`conda activate agents`
2. 运行 smoke test：`python -m src.test_agent_stage3`
3. 运行 agent 入口：`python -m src.agent_stage3 --question "这个项目现在支持什么？"`

## 更新说明

- 第一批工具已补充输入输出约束和异常兜底
- 已增加真实 agent 路由测试，可验证模型按问题自动选不同工具
=======
## 当前阶段

- Phase 4 已完成最小 MCP 服务壳子
- 已有工具：`knowledge_base_search`、`project_summary`、`project_notes_index`
- 知识源已收口到 `README.md` 和 `agent.md`

## 测试方法

1. `python -m src.test_stage2`
2. `python -m src.test_agent_stage3`
3. `python -m src.test_mcp_stage4`

## 使用注意事项

- `stdio` 模式是给 MCP 客户端连接的，不要把它当普通交互式命令行。
- `http://127.0.0.1:8000/` 返回 404 正常，真正入口是 `/mcp`。
- 新对话里如果无法调用工具，先确认 Codex 的 MCP 配置指向 `src.mcp_stage4`。

## 最新进展

- Phase 3 的工具调用与真实路由测试已完成
- Phase 4 的 MCP 服务和 smoke test 已完成
- 第一批工具已支持输入约束、异常兜底和跨入口复用
- RAG 测试文档已切换到 `data/laser_tracker_docs/`，内容为激光跟踪仪前沿研究示例
>>>>>>> 9c9be64 (已完成第三步的工具接入)
