import os

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletion



class LLMClient:
    """ 对OpenAI接口进行封装，负责接收请求，发起请求，返回结果"""

    def __init__(self,
        model:str|None = None,
        think:bool = False,
        temperature:float = 1.0) -> None:
        load_dotenv()
        self.client=OpenAI(
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url=os.getenv("OPENAI_BASE_URL"),
            timeout=120,
            max_retries=2
        )
        self.model = model if model is not None else os.getenv("OPENAI_MODEL")
        self.think = think
        self.temperature = temperature

    def chat(self, messages: list[dict]) -> ChatCompletion:
        request = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "reasoning_effort": "none" if not self.think else "medium",
            "temperature": self.temperature
        }

        return self.client.chat.completions.create(**request)
