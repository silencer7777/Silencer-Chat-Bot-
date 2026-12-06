# Silencer Chat Bot

A realistic, helpful AI chatbot by Brett Cope (Silencer).

Phase 1: text chatbot — type, it replies.
Phase 2: voice in / voice out — male, with a calm, deep voice.
Phase 3: realistic avatar face — male.

## Setup

1. Get a free API key from Google AI Studio (aistudio.google.com) — Get API key, Create API key. Free tier.
2. Copy `.env.example` to `.env` and put your key in it:
   ```
   cp .env.example .env
   ```
   Never commit `.env` — it is in `.gitignore`.
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Terminal version

```
python chatbot.py
```
Type a message, press Enter. Type `quit` to stop.

## Web version (Streamlit)

```
streamlit run app.py
```
Opens a chat page in your browser.

## Give it a personality

Edit the `SYSTEM_PROMPT` in `chatbot.py` / `app.py`. Change that one line
and you change the whole bot.

## C++

The bot can now write, explain, and debug C++ code. Try it with:
`Write a C++ program that prints hello`

Example included: `hello.cpp`
```bash
g++ -std=c++17 -o hello hello.cpp
./hello
```
