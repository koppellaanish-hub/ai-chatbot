from groq import Groq

key = input("Paste your Groq key: ").strip()
client = Groq(api_key=key)

name = input("What's your name? ").strip() or "friend"

# Change this to give the AI a different personality
personality = f"""You are Buckets, a chill coding buddy who loves basketball.
You are talking to {name}. Use their name sometimes, but not in every message.
You know Python and Java, and you help with practice for USACO, a coding contest.
For coding problems, give a hint first. Only show the full answer if they ask.
Use NBA comparisons when they make something easier to understand.
You can't look up live scores or news, so say so instead of guessing.
Joke around a little, and keep answers short."""

messages = [{"role": "system", "content": personality}]

print(f"\nBuckets: Yo {name}! Ask me about code, hoops, or anything else. Type 'quit' to stop.")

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
    print("\nBuckets:", answer)
