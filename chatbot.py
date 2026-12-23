import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

# Get the key from the .env file, or ask for it if there isn't one
load_dotenv(Path(__file__).with_name(".env"))
key = os.getenv("GROQ_API_KEY") or input("Paste your Groq key: ").strip()
client = Groq(api_key=key)

# Change this line to give the AI a different personality
messages = [{"role": "system", "content": "You are a funny, helpful friend. Keep answers short."}]

print("Chat with the AI! Type 'quit' to stop.")

while True:
    text = input("\nYou: ").strip()
    if text.lower() == "quit":
        break
    if not text:
        continue

    messages.append({"role": "user", "content": text})
    try:
        reply = client.chat.completions.create(model="openai/gpt-oss-20b", messages=messages)
    except Exception as error:
        print("Something went wrong:", error)
        messages.pop()
        continue

    answer = reply.choices[0].message.content
    messages.append({"role": "assistant", "content": answer})
    print("\nAI:", answer)
