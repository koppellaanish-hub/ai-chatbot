# Saves your Groq key in a file named .env, which Git ignores
from getpass import getpass
from pathlib import Path

key = getpass("Paste your Groq key and press Enter (it stays hidden): ").strip()

if key.startswith("gsk_"):
    Path(__file__).with_name(".env").write_text(f"GROQ_API_KEY={key}\n")
    print("Saved! Now run: python -m streamlit run app.py")
else:
    print("That doesn't look like a Groq key. It should start with gsk_")
