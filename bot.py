# Everything that talks to Groq
import os
from pathlib import Path

import groq
from dotenv import load_dotenv

MODEL = "openai/gpt-oss-20b"


def load_key():
    """Get the key from the .env file, or "" if there isn't one."""
    load_dotenv(Path(__file__).with_name(".env"))
    return os.getenv("GROQ_API_KEY", "").strip()


def get_reply(key, personality, chat):
    """Yield the AI's reply piece by piece, so it shows up as it's written."""
    stream = groq.Groq(api_key=key).chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": personality}] + chat,
        stream=True,
    )
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content


def explain_error(error):
    """Turn an error into something a person can act on."""
    if isinstance(error, groq.AuthenticationError):
        return "Groq didn't accept that key. Check it, or make a new one at console.groq.com/keys."
    if isinstance(error, groq.RateLimitError):
        return "You hit Groq's free limit. Wait a bit and try again."
    if isinstance(error, groq.NotFoundError):
        return "That AI model isn't available anymore. Change MODEL in bot.py."
    if isinstance(error, groq.APIConnectionError):
        return "Couldn't reach Groq. Check your internet connection."
    return f"Something went wrong: {error}"
