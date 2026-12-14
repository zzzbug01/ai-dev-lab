from .llm import LLMClient

class MiniAgent:
    """agent 本体，具备调用大模型的能力"""

    def __init__(self, llm: LLMClient | None = None, system_prompt:list[str] | None = None) -> None:
        self.llm = llm if llm is not None else LLMClient()
        self.system_prompt = system_prompt or []

    def run(self, question: str) -> str:
        messages = [{"role":"user", "content": question}]
        messages.extend({"role":"system", "content": prompt} for prompt in self.system_prompt)
        response = self.llm.chat(messages)
        if not response.choices[0].message.content:
            return "调用接口失败"
        else:
            return response.choices[0].message.content
