# 使用说明

运行方式：

```powershell
python -m src.minimal_rag --question "这个项目现在支持什么？"
```

模型约定：

- 聊天模型走 OpenAI 兼容中转站
- embedding 只读本地 `models/m3e-base`
- 不再依赖 Hugging Face 在线下载

