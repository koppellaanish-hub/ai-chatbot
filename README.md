# AI Chatbot

Meet **Buckets**, a coding buddy who loves basketball. It's a chatbot that runs in the terminal, written in Python. It sends your messages to an AI model through the [Groq](https://groq.com) API and remembers the conversation until you quit.

## Contents

- [Features](#features)
- [Run it](#run-it)
- [How it works](#how-it-works)
- [Make it your own](#make-it-your-own)
- [Fixing problems](#fixing-problems)
- [Keeping your key safe](#keeping-your-key-safe)
- [Limits](#limits)
- [Ideas for later](#ideas-for-later)

## Features

- Learns your name and remembers what you said earlier in the chat
- Helps with Python, Java and USACO practice, giving hints before full answers
- Explains things with NBA comparisons
- Has a personality you can rewrite in plain English
- Keeps running if a message fails
- Short enough to read in a minute, with only one library to install

## Run it

You need [Python](https://www.python.org) and a free API key from [console.groq.com](https://console.groq.com).

```bash
git clone https://github.com/koppellaanish-hub/ai-chatbot.git
cd ai-chatbot
python -m pip install groq
python chatbot.py
```

On a Mac, use `python3` instead of `python`.

Paste your key and type your name when it asks, then start chatting. Type `quit` to stop.

## How it works

The AI doesn't remember anything between messages, so the program does the remembering. It keeps the whole chat in a list called `messages` and sends all of it every time.

Each message in the list has a role:

| Role | Who it's from |
|---|---|
| `system` | Hidden instructions that set the personality |
| `user` | You |
| `assistant` | The AI |

For every message you type, the program:

1. Adds it to the list.
2. Sends the whole list to Groq.
3. Adds the reply to the list and prints it.

If something goes wrong in step 2, it prints the error and takes your message back out of the list, so you can try again.

## Make it your own

**Personality:** edit the `personality` text near the top of `chatbot.py`. For example:

```python
personality = f"You are a strict but caring gym coach. You are talking to {name}."
```

If you change the bot's name, change `Buckets` in the two `print` lines too.

**Model:** it uses `openai/gpt-oss-20b`. To try another one, change the `model` name to one from [Groq's list](https://console.groq.com/docs/models).

## Fixing problems

| Problem | Fix |
|---|---|
| `No module named 'groq'` | Run `python -m pip install groq` |
| Error 401 | The key is wrong. Copy it again from Groq |
| Error 429 | You hit the free limit. Wait a bit and try again |
| Error 404 | The model may be gone. Pick another from Groq's list |

## Keeping your key safe

An API key works like a password. The program asks for it each time and never saves it. Don't put your key in the code or upload it to GitHub.

## Limits

- It forgets the chat when you quit.
- Long chats use up the free limit faster, because the whole chat is sent every time.
- It can't look up live scores or news.
- The AI can be wrong, so check anything important.
- The key shows on the screen when you paste it.

## Ideas for later

- Save chats to a file
- Show the reply word by word as it's written
- Pick a personality from a menu
- Add a web page to chat on
