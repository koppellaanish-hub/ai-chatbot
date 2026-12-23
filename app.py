# The web page. Run with: python -m streamlit run app.py
import streamlit as st

from bot import explain_error, get_reply, load_key
from personalities import PERSONALITIES, STARTERS


def clear_chat():
    st.session_state.chat = []


def forget_key():
    st.session_state.typed_key = ""


def use_starter(starter):
    st.session_state.starter = starter


st.set_page_config(page_title="AI Chatbot", page_icon="💬")
st.session_state.setdefault("chat", [])
st.session_state.setdefault("typed_key", "")

st.title("💬 AI Chatbot")

# Use the key from .env, or ask for one
saved_key = load_key()
key = saved_key or st.session_state.typed_key
if not key:
    with st.form("key_form"):
        typed = st.text_input("Groq API key", type="password")
        st.caption(
            "Get a free key at [console.groq.com/keys](https://console.groq.com/keys). "
            "To skip this step next time, run setup_key.py."
        )
        if st.form_submit_button("Start chatting", type="primary") and typed.strip():
            st.session_state.typed_key = typed.strip()
            st.rerun()
    st.stop()

with st.sidebar:
    choice = st.selectbox("Personality", [*PERSONALITIES, "✏️ Make your own"])
    if choice in PERSONALITIES:
        personality = PERSONALITIES[choice]
    else:
        personality = st.text_area("Describe it", "You are a wise old wizard.")
    st.button("Clear chat", on_click=clear_chat, use_container_width=True)
    if not saved_key:
        st.button("Change key", on_click=forget_key, use_container_width=True)

# The message is whatever was typed, or the starter button that was clicked
text = st.chat_input("Type a message") or st.session_state.pop("starter", None)

if not st.session_state.chat and not text:
    st.write("Say anything, or start with one of these:")
    for column, starter in zip(st.columns(len(STARTERS)), STARTERS):
        column.button(starter, on_click=use_starter, args=(starter,), use_container_width=True)

for message in st.session_state.chat:
    st.chat_message(message["role"]).markdown(message["content"])

if text:
    st.chat_message("user").markdown(text)
    chat = st.session_state.chat + [{"role": "user", "content": text}]
    with st.chat_message("assistant"):
        try:
            answer = st.write_stream(get_reply(key, personality, chat))
            # Only save the message if the AI answered it
            st.session_state.chat = chat + [{"role": "assistant", "content": answer}]
        except Exception as error:
            st.error(explain_error(error))
