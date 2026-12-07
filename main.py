"""FastAPI 网关：把 Agent 包装成三种企业交付形态。

- HTTP API：/api/chat（供系统集成）
- IM 机器人：/webhook/dingtalk、/webhook/feishu（企微/钉钉/飞书）
- Web 工作台：/（静态页面）

运行：uvicorn main:app --host 0.0.0.0 --port 8000
"""

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from agent.assistant import Assistant
from agent.llm import LLM

app = FastAPI(title="企业 AI 助手网关", description="客服/运营 Agent 的多形态交付示范")

llm = LLM()
assistant = Assistant(llm)


class ChatRequest(BaseModel):
    message: str
    skill: str = "qa"  # qa | copywriting | summary


# ---------- 1. HTTP API（系统集成） ----------
@app.post("/api/chat")
def api_chat(req: ChatRequest):
    reply = assistant.chat(req.message, req.skill)
    return {"reply": reply, "skill": req.skill}


# ---------- 2. IM 机器人 Webhook ----------
@app.post("/webhook/dingtalk")
async def webhook_dingtalk(request: Request):
    """钉钉自定义机器人（outgoing）：收 text 消息，回 text。"""
    data = await request.json()
    text = (data.get("text") or {}).get("content", "") or data.get("content", "")
    if not text:
        return {"msgtype": "text", "text": {"content": "请发送文本消息"}}
    reply = assistant.chat(text)
    return {"msgtype": "text", "text": {"content": reply}}


@app.post("/webhook/feishu")
async def webhook_feishu(request: Request):
    """飞书自定义机器人：处理 URL 验证 + 消息事件。"""
    data = await request.json()
    # URL 验证（首次配置时飞书会发 challenge）
    if data.get("type") == "url_verification":
        return {"challenge": data.get("challenge")}
    # 消息事件
    message = (data.get("event") or {}).get("message") or {}
    content = message.get("content") or "{}"
    import json as _json
    try:
        text = _json.loads(content).get("text", "")
    except Exception:
        text = ""
    if not text:
        return {"code": 0}
    reply = assistant.chat(text)
    return {"msg_type": "text", "content": {"text": reply}}


@app.post("/webhook/wecom")
async def webhook_wecom(request: Request):
    """企业微信群机器人：收 text 消息，回 text。"""
    data = await request.json()
    text = (data.get("text") or {}).get("content", "") or data.get("content", "")
    if not text:
        return {"msgtype": "text", "text": {"content": "请发送文本消息"}}
    reply = assistant.chat(text)
    return {"msgtype": "text", "text": {"content": reply}}


# ---------- 3. Web 工作台 ----------
@app.get("/")
def index():
    return FileResponse("web/index.html")


app.mount("/static", StaticFiles(directory="web"), name="static")
