"""
Project 1: Rule-Based AI Chatbot
DecodeLabs — Industrial Training Kit (Batch 2026)

Architecture: IPO Model (Input -> Process -> Output)
- Input Loop: continuous 'while' cycle
- Sanitization: lowercased, whitespace-stripped input
- Knowledge Base: dictionary (O(1) lookup) instead of an if-elif ladder
- Fallback: default response for unknown intents
- Exit Strategy: clean break command
"""

import random

# -----------------------------
# PHASE 0: KNOWLEDGE BASE
# -----------------------------
# Each intent maps to a LIST of possible replies, so the bot doesn't
# sound too robotic/repetitive (a small "unique personality" touch).
knowledge_base = {
    "hello": ["Hi there!", "Hello! How can I help you today?", "Hey! Good to see you."],
    "hi": ["Hello!", "Hi! What's on your mind?"],
    "how are you": ["I'm just a bunch of if-else logic, but I'm doing great!", "Running smoothly, thanks for asking!"],
    "what is your name": ["I'm RuleBot, your friendly rule-based assistant.", "Call me RuleBot."],
    "what can you do": ["I can chat using predefined rules — ask me a greeting, my name, or say bye!"],
    "help": ["Try saying: hello, how are you, what is your name, what can you do, or bye."],
    "thank you": ["You're welcome!", "Anytime!"],
    "thanks": ["No problem!", "Happy to help!"],
}

EXIT_COMMANDS = {"bye", "exit", "quit"}
FALLBACK_RESPONSES = [
    "I do not understand. Could you rephrase that?",
    "Sorry, I don't have a rule for that yet.",
    "Hmm, I'm not sure how to respond to that.",
]


def sanitize(raw_input: str) -> str:
    """PHASE 1: Input & Sanitization — normalize case and whitespace."""
    return raw_input.lower().strip()


def get_response(clean_input: str) -> str:
    """PHASE 2: Process — dictionary lookup with atomic fallback via .get()."""
    if clean_input in knowledge_base:
        return random.choice(knowledge_base[clean_input])
    return random.choice(FALLBACK_RESPONSES)


def run_chatbot():
    """PHASE 3: The Heartbeat — infinite loop until the kill command."""
    print("RuleBot: Hello! I'm your rule-based chatbot. Type 'bye' to exit.")

    while True:  # INPUT LOOP
        raw_input_text = input("You: ")
        clean_input = sanitize(raw_input_text)

        if clean_input in EXIT_COMMANDS:  # EXIT STRATEGY / KILL COMMAND
            print("RuleBot: Goodbye! Have a great day.")
            break

        reply = get_response(clean_input)
        print(f"RuleBot: {reply}")


if __name__ == "__main__":
    run_chatbot()