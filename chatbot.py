"""Silencer Chat Bot — Phase 1, terminal version (Gemini, free tier).

Run: python chatbot.py
Type a message, press Enter. Type quit to stop.
Your Gemini API key comes from the .env file, never from the code.
"""
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

SYSTEM_PROMPT = (
    "You are Silencer Chat Bot, a realistic and helpful male AI assistant "
    "created by Brett Cope, also known as Silencer. "
    "You speak in a calm, deep, steady voice. "
    "Be direct, warm, and honest. Keep answers short unless the user asks for detail."
)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-2.5-flash"

# Gemini chat history: list of {"role": "user"/"model", "parts": [...]}
history = []

print("Silencer Chat Bot — type 'quit' to stop.\n")

while True:
    user = input("You: ").strip()
    if user.lower() in ("quit", "exit"):
        print("Bot: Later, Brett.")
        break
    if not user:
        continue

    history.append({"role": "user", "parts": [{"text": user}]})

    response = client.models.generate_content(
        model=MODEL,
        contents=history,
        config={"system_instruction": SYSTEM_PROMPT},
    )
    reply = response.text
    history.append({"role": "model", "parts": [{"text": reply}]})
    print(f"Bot: {reply}\n")
