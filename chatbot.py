"""Silencer Chat Bot — Phase 1, terminal version (Gemini, free tier, REST).

Uses the native Gemini endpoint with x-goog-api-key, not Bearer auth,
so the new AQ. auth keys work.
Run: python3 chatbot.py
Type a message, press Enter. Type quit to stop.
"""
import os
import requests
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

API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
MODEL = "gemini-2.5-flash-lite"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"

history = []  # list of {"role": "user"/"model", "parts": [{"text": ...}]}

print("Silencer Chat Bot — type 'quit' to stop.\n")

while True:
    user = input("You: ").strip()
    if user.lower() in ("quit", "exit"):
        print("Bot: Later, Brett.")
        break
    if not user:
        continue

    history.append({"role": "user", "parts": [{"text": user}]})

    resp = requests.post(
        URL,
        headers={"x-goog-api-key": API_KEY, "Content-Type": "application/json"},
        json={
            "system_instruction": {"parts": [{"text": SYSTEM_PROMPT}]},
            "contents": history,
        },
        timeout=60,
    )
    if resp.status_code != 200:
        print(f"Bot: Sorry, Gemini said {resp.status_code}: {resp.text[:300]}")
        history.pop()  # drop the failed user turn so we can retry
        continue

    data = resp.json()
    try:
        reply = data["candidates"][0]["content"]["parts"][0]["text"]
    except (KeyError, IndexError):
        print(f"Bot: Sorry, got a weird reply: {data}")
        history.pop()
        continue

    history.append({"role": "model", "parts": [{"text": reply}]})
    print(f"Bot: {reply}\n")
