# Simple Chatbot

A classic ELIZA-style pattern-matching chatbot in pure Python. No dependencies, no API keys — just regex rules and pronoun reflection.

## Usage

```bash
python chatbot.py
```

Then type to chat:

```
Chatbot: Hello, I'm here to listen. Type 'bye' to leave.
You: I am feeling anxious
Chatbot: How long have you been feeling anxious?
You: I can't focus on my work
Chatbot: What would it take for you to focus on your work?
You: bye
Chatbot: Goodbye! Take care.
```

## How it works

1. The user's message is matched against a list of regex patterns.
2. The first matching pattern picks a random response template.
3. Captured groups are "reflected" — pronouns get swapped (`I` → `you`, `my` → `your`, etc.) so the bot mirrors the user's phrasing back.
4. If nothing else matches, a generic prompt keeps the conversation going.

## Extending

Add your own `(pattern, [responses])` tuples to the `RULES` list in `chatbot.py`. Use `{0}`, `{1}` placeholders in responses to insert reflected captured groups.
