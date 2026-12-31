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
prompt = "suggest a name for my clothing company"
message_system={
    "role" : "system",
    "content" : "you are a brand manager who suggests name for a company. name should be in one word"
}
message = {
    "role":role,
    "content":prompt
}
messages=[message_system, message]
# temprature by default it 0 meaning safe[0,2]
response= client.chat.completions.create(model=model, messages=messages, temperature=2)
# print(response)
answer = response.choices[0].message.content
print("-----------------------------------------------------------------------------")
print(answer)