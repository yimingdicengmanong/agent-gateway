"""企业助手 Agent：客服问答 / 运营文案 / 数据总结三个能力。"""

from .llm import LLM


class Assistant:
    """客服 + 运营 Agent，暴露三种能力。"""

    def __init__(self, llm: LLM):
        self.llm = llm

    def qa(self, question: str) -> str:
        system = "你是企业客服助手。专业、简洁、友好地回答用户问题，中文回复。"
        return self.llm.invoke(system, question)

    def copywriting(self, topic: str) -> str:
        system = (
            "你是资深运营文案。根据主题生成 2~3 条不同风格的营销文案"
            "（标注平台：小红书/朋友圈/公众号），每条附一句简短说明。中文回复。"
        )
        return self.llm.invoke(system, f"主题：{topic}")

    def summary(self, content: str) -> str:
        system = (
            "你是运营数据分析助手。把输入的数据/内容总结成结构化周报要点："
            "关键指标、变化趋势、结论建议。用 Markdown 列表，中文回复。"
        )
        return self.llm.invoke(system, f"数据/内容：\n{content}")

    def chat(self, message: str, skill: str = "qa") -> str:
        if skill == "copywriting":
            return self.copywriting(message)
        if skill == "summary":
            return self.summary(message)
        return self.qa(message)
