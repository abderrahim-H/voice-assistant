from pathlib import Path

import streamlit as st

from brain import ASSISTANT_NAME, get_reply
from capture import run_and_capture
from main import listen_once, shorten_reply
from speaker import speak

AVATAR_PATH = Path("assets/rachel.png")
RACHEL_AVATAR = str(AVATAR_PATH) if AVATAR_PATH.exists() else None

st.set_page_config(page_title=ASSISTANT_NAME, page_icon="🎙️")


def chat_bubble(role):
    if role == "assistant":
        return st.chat_message(ASSISTANT_NAME, avatar=RACHEL_AVATAR)
    return st.chat_message("user")


if "messages" not in st.session_state:
    st.session_state.messages = []
if "previous_id" not in st.session_state:
    st.session_state.previous_id = None

st.sidebar.title(ASSISTANT_NAME)
st.sidebar.caption("Your voice assistant")
speak_replies = st.sidebar.checkbox("Speak replies aloud", value=True)
talk = st.sidebar.button("🎤 Talk (5 seconds)")
if st.sidebar.button("New conversation"):
    st.session_state.messages = []
    st.session_state.previous_id = None

greeting_box = st.empty()
if not st.session_state.messages:
    greeting_box.markdown(
        f"## Hi, I'm {ASSISTANT_NAME}.\n\nHow can I help you today?"
    )

for message in st.session_state.messages:
    with chat_bubble(message["role"]):
        st.markdown(message["content"])

typed = st.chat_input(f"Message {ASSISTANT_NAME}...")

user_text = None
if typed:
    user_text = typed.strip()
elif talk:
    with st.spinner("Listening... speak now"):
        user_text, notes = run_and_capture(listen_once)
    if user_text is None:
        st.warning(notes or "I could not hear you. Try again.")

if user_text:
    greeting_box.empty()
    st.session_state.messages.append({"role": "user", "content": user_text})
    with chat_bubble("user"):
        st.markdown(user_text)

    with chat_bubble("assistant"):
        with st.spinner(f"{ASSISTANT_NAME} is thinking..."):
            result, notes = run_and_capture(
                get_reply, user_text, st.session_state.previous_id
            )
        reply, new_id = result

        if reply is None:
            st.error(notes or "I could not answer.")
        else:
            st.session_state.previous_id = new_id
            reply = shorten_reply(reply)
            st.markdown(reply)
            st.session_state.messages.append(
                {"role": "assistant", "content": reply}
            )

            if speak_replies:
                with st.spinner(f"{ASSISTANT_NAME} is speaking..."):
                    spoken, notes = run_and_capture(speak, reply)
                if not spoken:
                    st.warning(notes or "I could not speak the reply.")