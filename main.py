from time import time
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL"),
    timeout=120.0,
    max_retries=2,
)

response = client.chat.completions.create(
    model=os.getenv("OPENAI_MODEL", "grok4.7"),
    messages=[
        {"role":"system", "content": "你是一个专业的ai助手，回答用户问题时要一步一步的思考，并且输出展示思考过程，并最终给出答案"},
        {"role":"user", "content": "脑筋急转弯：树上有10只鸟，猎人用枪打死一只，剩几只"}
    ],
    stream=False,
)

print(response)

print(response.choices[0].message.content)
