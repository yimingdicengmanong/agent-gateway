"""接口测试：验证 HTTP API 与 IM 机器人 webhook。

用法：python tests/test_api.py
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_api_chat():
    r = client.post("/api/chat", json={"message": "你们的售后政策是什么？", "skill": "qa"})
    assert r.status_code == 200
    assert r.json().get("reply"), "回复为空"
    print("✅ /api/chat (qa) 正常")


def test_api_copywriting():
    r = client.post("/api/chat", json={"message": "中秋月饼促销", "skill": "copywriting"})
    assert r.status_code == 200
    assert r.json().get("reply")
    print("✅ /api/chat (copywriting) 正常")


def test_api_summary():
    r = client.post(
        "/api/chat",
        json={"message": "本周销售额 10 万，环比 +20%；客单价 200，环比 -5%", "skill": "summary"},
    )
    assert r.status_code == 200
    assert r.json().get("reply")
    print("✅ /api/chat (summary) 正常")


def test_dingtalk():
    r = client.post("/webhook/dingtalk", json={"msgtype": "text", "text": {"content": "你好"}})
    assert r.status_code == 200
    assert r.json()["msgtype"] == "text"
    assert r.json()["text"]["content"]
    print("✅ /webhook/dingtalk 正常")


def test_feishu():
    # URL 验证
    r = client.post("/webhook/feishu", json={"type": "url_verification", "challenge": "abc123"})
    assert r.json()["challenge"] == "abc123"
    # 消息事件
    r = client.post(
        "/webhook/feishu",
        json={"event": {"message": {"content": '{"text":"你好"}'}}},
    )
    assert r.status_code == 200
    print("✅ /webhook/feishu 正常")


def test_wecom():
    r = client.post("/webhook/wecom", json={"msgtype": "text", "text": {"content": "你好"}})
    assert r.status_code == 200
    assert r.json()["text"]["content"]
    print("✅ /webhook/wecom 正常")


def test_index():
    r = client.get("/")
    assert r.status_code == 200
    print("✅ / (Web 工作台) 正常")


if __name__ == "__main__":
    test_api_chat()
    test_api_copywriting()
    test_api_summary()
    test_dingtalk()
    test_feishu()
    test_wecom()
    test_index()
    print("\n🎉 全部接口测试通过")
