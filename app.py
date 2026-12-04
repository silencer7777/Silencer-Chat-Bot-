"""Silencer Chat Bot — Phase 1, web version (Streamlit, Gemini free tier).

Run: streamlit run app.py
"""
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

SYSTEM_PROMPT = (
    "You are Silencer Chat Bot, a realistic and helpful male AI assistant "
    "created by Brett Cope, also known as Silencer. "
    "You speak in a calm, deep, steady voice. "
    "Be direct, warm, and honest. Keep answers short unless the user asks for detail."
)
MODEL = "gemini-2.5-flash"

st.set_page_config(page_title="Silencer Chat Bot")
st.title("Silencer Chat Bot")

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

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

    response = client.models.generate_content(
        model=MODEL,
        contents=st.session_state.history,
        config={"system_instruction": SYSTEM_PROMPT},
    )
    reply = response.text
    st.session_state.history.append({"role": "model", "parts": [{"text": reply}]})
    with st.chat_message("assistant"):
        st.markdown(reply)
