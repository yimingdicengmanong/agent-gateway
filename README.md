# 🏢 Agent Gateway（企业级 Agent 交付示范）

![CI](https://github.com/yimingdicengmanong/agent-gateway/actions/workflows/ci.yml/badge.svg)

演示**企业里客服/运营 Agent 的真实交付形态**——不是给你一个客户端，而是三种形态：
**HTTP API（系统集成）+ IM 机器人（企微/钉钉/飞书）+ Web 工作台**。

> 背景：企业 Agent 的主流形态是「IM 机器人 + Web 工作台 + API」，桌面客户端只占一小部分（复杂办公任务）。本项目把这三种形态一次做齐。

## ✨ 三种交付形态

| 形态 | 端点 | 谁在用 |
|------|------|--------|
| **HTTP API** | `POST /api/chat` | 业务系统集成（CRM/客服系统/运营后台调用） |
| **IM 机器人** | `POST /webhook/dingtalk`、`/webhook/feishu`、`/webhook/wecom` | 员工在群里 @ 机器人 |
| **Web 工作台** | `GET /` | 人直接在网页用 |

## 🧠 Agent 能力

| 能力 | 说明 |
|------|------|
| 💬 客服问答（qa） | 专业回答用户问题 |
| ✍️ 运营文案（copywriting） | 生成小红书/朋友圈/公众号营销文案 |
| 📊 数据总结（summary） | 把数据总结成结构化周报 |

## 🚀 快速开始

```bash
pip install -r requirements.txt
cp .env.example .env   # 填入 DEEPSEEK_API_KEY

# 启动服务
uvicorn main:app --host 0.0.0.0 --port 8000

# 跑接口测试
python tests/test_api.py
```

- Web 工作台：http://127.0.0.1:8000
- API 文档（FastAPI 自动生成）：http://127.0.0.1:8000/docs

## 🧪 接口示例

```bash
# HTTP API
curl -X POST http://127.0.0.1:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"中秋月饼促销","skill":"copywriting"}'

# 钉钉机器人 webhook
curl -X POST http://127.0.0.1:8000/webhook/dingtalk \
  -H "Content-Type: application/json" \
  -d '{"msgtype":"text","text":{"content":"你好"}}'
```

## 🏗️ 架构

```mermaid
flowchart LR
    A[CRM/客服系统] -->|HTTP API| G[FastAPI 网关]
    B[钉钉/飞书群] -->|Webhook| G
    C[员工浏览器] -->|Web 工作台| G
    G --> D[Agent 能力层<br/>qa/copywriting/summary]
    D --> E[多模型<br/>DeepSeek/GPT]
```

## 📁 目录结构

```
agent-gateway/
├── main.py              # FastAPI 网关（API + webhook + 静态工作台）
├── agent/
│   ├── assistant.py     # 客服/运营 Agent（三种能力）
│   └── llm.py           # 多模型客户端
├── web/index.html       # Web 工作台
├── tests/test_api.py    # 接口测试（TestClient）
└── docs/ARCHITECTURE.md
```

## 📖 文档

- [架构详解](docs/ARCHITECTURE.md)

## 📄 License

[MIT](LICENSE)
