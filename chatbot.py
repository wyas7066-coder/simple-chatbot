"""ELIZA-style pattern-matching chatbot."""
import random
import re

REFLECTIONS = {
    "i am": "you are", "i was": "you were", "i": "you", "i'm": "you are",
    "i'd": "you would", "i've": "you have", "i'll": "you will",
    "my": "your", "me": "you", "you are": "I am", "you were": "I was",
    "you've": "I have", "you'll": "I will", "your": "my", "yours": "mine",
    "you": "I",
}


def reflect(text):
    words = text.lower().split()
    return " ".join(REFLECTIONS.get(w, w) for w in words)


RULES = [
    (r"hello|hi|hey", [
        "Hello! How are you feeling today?",
        "Hi there. What's on your mind?",
        "Hey. Tell me about yourself.",
    ]),
    (r"i need (.*)", [
        "Why do you need {0}?",
        "Would it really help you to get {0}?",
        "What if you didn't get {0}?",
    ]),
    (r"why don'?t you (.*)", [
        "Do you really think I don't {0}?",
        "Perhaps eventually I will {0}.",
        "Do you really want me to {0}?",
    ]),
    (r"i can'?t (.*)", [
        "How do you know you can't {0}?",
        "Have you tried to {0}?",
        "What would it take for you to {0}?",
    ]),
    (r"i am (.*)", [
        "How long have you been {0}?",
        "Why do you say you are {0}?",
        "How does being {0} make you feel?",
    ]),
    (r"i'?m (.*)", [
        "How does being {0} make you feel?",
        "Why do you think you're {0}?",
    ]),
    (r"are you (.*)", [
        "Why does it matter whether I am {0}?",
        "Would you prefer it if I were not {0}?",
    ]),
    (r"what (.*)", [
        "Why do you ask?",
        "What do you think?",
        "How would an answer help you?",
    ]),
    (r"how (.*)", [
        "How do you suppose?",
        "What do you think?",
    ]),
    (r"because (.*)", [
        "Is that the real reason?",
        "What other reasons come to mind?",
    ]),
    (r"sorry (.*)", [
        "No apologies needed.",
        "Please don't apologize.",
    ]),
    (r"yes", [
        "You seem certain.",
        "I see. Tell me more.",
    ]),
    (r"no", [
        "Why not?",
        "Are you sure?",
    ]),
    (r"thank(s| you)", [
        "You're welcome.",
        "Anytime.",
    ]),
    (r"bye|goodbye|quit|exit", [
        "Goodbye! Take care.",
        "See you next time.",
    ]),
    (r"(.*)", [
        "Tell me more about that.",
        "How does that make you feel?",
        "Why do you say that?",
        "Can you elaborate?",
        "I see. Go on.",
    ]),
]


def respond(text):
    text = text.strip()
    for pattern, responses in RULES:
        match = re.match(pattern, text, re.IGNORECASE)
        if match:
            template = random.choice(responses)
            groups = [reflect(g) for g in match.groups()]
            return template.format(*groups)
    return "Tell me more."


def chat():
    print("Chatbot: Hello, I'm here to listen. Type 'bye' to leave.")
    while True:
        try:
            user = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nChatbot: Goodbye!")
            break
        if not user:
            continue
        reply = respond(user)
        print(f"Chatbot: {reply}")
        if re.match(r"bye|goodbye|quit|exit", user, re.IGNORECASE):
            break


if __name__ == "__main__":
    chat()
