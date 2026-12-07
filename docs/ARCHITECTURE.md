# 架构详解

## 1. 核心问题：企业 Agent 怎么交付？

很多人的误区是「做个客户端给员工用」。实际上，企业 Agent 的主流形态是：

| 形态 | 占比 | 场景 |
|------|------|------|
| IM 机器人（企微/钉钉/飞书） | 最常见 | 群里 @ 机器人：查数据、生成文案、周报 |
| Web 工作台 | 常见 | 嵌入客服系统/后台的 AI 功能 |
| HTTP API | 底层基础 | 对接 CRM/ERP/工单系统 |
| 桌面客户端 | 少数 | 复杂办公任务（读本地文件、跨软件） |

本项目把前三种形态一次做齐，用一个 FastAPI 网关统一暴露。

## 2. 架构

```
                 ┌─────────────┐
 CRM/客服系统 ──→│             │
                 │   FastAPI   │──→ Agent 能力层 ──→ 多模型
 钉钉/飞书 ─────→│    网关     │    (qa/copywriting/summary)  (DeepSeek/GPT)
                 │             │
 员工浏览器 ────→│             │
                 └─────────────┘
```

## 3. 三种形态的实现

### HTTP API（`/api/chat`）
- 输入：`{"message": "...", "skill": "qa|copywriting|summary"}`
- 输出：`{"reply": "...", "skill": "..."}`
- 用途：业务系统通过 HTTP 调用（客服系统、运营后台、定时任务）

### IM 机器人 Webhook
- **钉钉**：接收 `{"text":{"content":"..."}}`，返回 `{"msgtype":"text","text":{"content":"..."}}`
- **飞书**：处理 `url_verification`（challenge 验证）+ 消息事件
- 配置：在钉钉/飞书后台创建自定义机器人，把回调 URL 指向本服务的 webhook

### Web 工作台（`/`）
- 静态页面 + 调用 `/api/chat`
- 给人直接使用，带能力选择器（客服/文案/总结）

## 4. 为什么用 FastAPI

- 自动生成交互式 API 文档（`/docs`），企业对接友好
- Pydantic 校验请求体
- 原生支持异步 webhook 处理
- 与 uvicorn 搭配，生产级部署（`--workers`）

## 5. 扩展点

- **接入企业微信**：加一个 `/webhook/wecom` 端点（企微消息格式略有不同）
- **鉴权**：API 加 token 鉴权，webhook 加签名校验
- **接入业务系统**：把 Agent 返回改成结构化 JSON（工单分类、意图识别）
- **多模型路由**：`agent/llm.py` 已支持 DeepSeek/GPT 降级，可加更多模型
