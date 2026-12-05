import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
model = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

reply = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": "Say hello in one line"}],
)
print(reply.choices[0].message.content)