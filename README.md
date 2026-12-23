# AI Chatbot

A chatbot written in Python, with a web page and a terminal version. It sends your messages to an AI model through the [Groq](https://groq.com) API and remembers the conversation until you close it.

**[Try it here](https://anish-ai-chatbot.onrender.com)** (it can take about a minute to wake up)

![The chat page](screenshot.png)

## Contents

- [Features](#features)
- [Run it](#run-it)
- [Put it online](#put-it-online)
- [How it works](#how-it-works)
- [Files](#files)
- [Make it your own](#make-it-your-own)
- [Fixing problems](#fixing-problems)
- [Keeping your key safe](#keeping-your-key-safe)
- [Limits](#limits)
- [Ideas for later](#ideas-for-later)

## Features

- Remembers what you said earlier in the chat
- Shows replies on the web page as they're being written
- Has four personalities to pick from, or you can write your own
- Keeps running if a message fails
- Keeps your API key in a private file that Git ignores

## Run it

You need [Python](https://www.python.org). On a Mac, use `python3` instead of `python`.

**1. Download it and install the libraries**

```bash
git clone https://github.com/koppellaanish-hub/ai-chatbot.git
cd ai-chatbot
python -m pip install -r requirements.txt
```

**2. Get a free API key**

Sign up at [console.groq.com](https://console.groq.com), open [API Keys](https://console.groq.com/keys), and create one. Copy it right away, because Groq only shows it once.

**3. Save the key**

```bash
python setup_key.py
```

Paste your key when it asks. It stays hidden while you paste, and gets saved in a file named `.env`.

**4. Start chatting**

```bash
python -m streamlit run app.py
```

This opens the web page. To chat in the terminal instead, run `python chatbot.py` and type `quit` to stop.

## Put it online

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/koppellaanish-hub/ai-chatbot)

This makes your own copy on [Render](https://render.com), which has a free plan. Paste your Groq key when it asks for `GROQ_API_KEY`. Everyone who uses your copy shares that key's free limit, but they can't see the key.

## How it works

The AI doesn't remember anything between messages, so the program does the remembering. It keeps the whole chat in a list called `messages` and sends all of it every time.

The web page does the same thing with a list called `chat`.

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

## Files

| File | What it does |
|---|---|
| `app.py` | The web page, made with Streamlit |
| `bot.py` | Loads the key, talks to Groq and explains errors |
| `personalities.py` | The personalities and starter buttons |
| `chatbot.py` | The terminal version |
| `setup_key.py` | Saves your key in `.env` |
| `.env.example` | Shows what `.env` should look like |
| `.gitignore` | Keeps `.env` off GitHub |
| `render.yaml` | Settings for putting it online |
| `.streamlit/config.toml` | The web page's colors |

## Make it your own

**Web page personalities:** add a line to `personalities.py`, or pick "Make your own" on the page.

**Terminal personality:** edit the `system` message near the top of `chatbot.py`. For example:

```python
messages = [{"role": "system", "content": "You are a strict but caring gym coach."}]
```

**Model:** it uses `openai/gpt-oss-20b`. To try another one, change `MODEL` in `bot.py` and `model` in `chatbot.py` to one from [Groq's list](https://console.groq.com/docs/models).

## Fixing problems

| Problem | Fix |
|---|---|
| `No module named ...` | Run `python -m pip install -r requirements.txt` |
| Error 401 | The key is wrong. Make a new one and run `setup_key.py` again |
| Error 429 | You hit the free limit. Wait a bit and try again |
| Error 404 | The model may be gone. Pick another from Groq's list |

## Keeping your key safe

An API key works like a password. `setup_key.py` saves it in `.env` on your computer, and `.gitignore` stops Git from uploading that file. Don't put your key in the code, in `.env.example` or in screenshots.

If a key ever leaks, delete it on Groq and make a new one.

## Limits

- It forgets the chat when you quit or refresh the page.
- Long chats use up the free limit faster, because the whole chat is sent every time.
- The AI can be wrong, so check anything important.

## Ideas for later

- Save chats to a file
- Pick between AI models on the web page
- Let the chat read files you upload
