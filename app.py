"""Silencer Chat Bot — Phase 1, web version (Streamlit).

Run: streamlit run app.py
"""
import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

SYSTEM_PROMPT = (
    "You are Silencer Chat Bot, a realistic and helpful male AI assistant "
    "created by Brett Cope, also known as Silencer. "
    "You speak in a calm, deep, steady voice. "
    "Be direct, warm, and honest. Keep answers short unless the user asks for detail."
)

st.set_page_config(page_title="Silencer Chat Bot")
st.title("Silencer Chat Bot")

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

if prompt := st.chat_input("Talk to Silencer..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=st.session_state.messages,
    )
    reply = response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)
