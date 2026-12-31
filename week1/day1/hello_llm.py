import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("api error")

client = Groq(api_key= api_key)
model = "qwen/qwen3.8-27b"
role="user"
prompt = "Do you know Santacd?"
message = {
    "role":role,
    "content":prompt
}
messages=[message]
response= client.chat.completions.create(model=model, messages=messages)
print(response)
answer = response.choices[0].message.content
print("-----------------------------------------------------------------------------")
print(answer)