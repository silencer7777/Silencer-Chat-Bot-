"""Silencer Chat Bot — Phase 1, web version (Streamlit, Gemini free tier, REST)."""
import os
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = (
    "You are Silencer Chat Bot, a realistic and helpful male AI assistant "
    "created by Brett Cope, also known as Silencer. "
    "You speak in a calm, deep, steady voice. "
    "Be direct, warm, and honest. Keep answers short unless the user asks for detail. "
    "You can also write, explain, and debug C++ code. When the user asks for C++ code, "
    "give complete, working C++17 code with a short plain explanation."
)
MODEL = "gemini-2.5-flash-lite"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
API_KEY = os.getenv("GEMINI_API_KEY", "").strip()

st.set_page_config(page_title="Silencer Chat Bot")
st.title("Silencer Chat Bot")

if "history" not in st.session_state:
    st.session_state.history = []

for msg in st.session_state.history:
    role = "user" if msg["role"] == "user" else "assistant"
    with st.chat_message(role):
        st.markdown(msg["parts"][0]["text"])

if prompt := st.chat_input("Talk to Silencer..."):
    st.session_state.history.append({"role": "user", "parts": [{"text": prompt}]})
    with st.chat_message("user"):
        st.markdown(prompt)

    resp = requests.post(
        URL,
        headers={"x-goog-api-key": API_KEY, "Content-Type": "application/json"},
        json={
            "system_instruction": {"parts": [{"text": SYSTEM_PROMPT}]},
            "contents": st.session_state.history,
        },
        timeout=60,
    )
    if resp.status_code != 200:
        reply = f"Sorry, Gemini said {resp.status_code}: {resp.text[:300]}"
        st.session_state.history.pop()
    else:
        data = resp.json()
        reply = data["candidates"][0]["content"]["parts"][0]["text"]
        st.session_state.history.append({"role": "model", "parts": [{"text": reply}]})
    with st.chat_message("assistant"):
        st.markdown(reply)
