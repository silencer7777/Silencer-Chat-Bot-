"""Silencer Chat Bot — Phase 1, terminal version.

Run: python chatbot.py
Type a message, press Enter. Type quit to stop.
Your OpenAI API key comes from the .env file, never from the code.
"""
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

SYSTEM_PROMPT = (
    "You are Silencer Chat Bot, a realistic and helpful male AI assistant "
    "created by Brett Cope, also known as Silencer. "
    "You speak in a calm, deep, steady voice. "
    "Be direct, warm, and honest. Keep answers short unless the user asks for detail."
)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

messages = [{"role": "system", "content": SYSTEM_PROMPT}]

print("Silencer Chat Bot — type 'quit' to stop.\n")

while True:
    user = input("You: ").strip()
    if user.lower() in ("quit", "exit"):
        print("Bot: Later, Brett.")
        break
    if not user:
        continue

    messages.append({"role": "user", "content": user})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
    )
    reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    print(f"Bot: {reply}\n")
