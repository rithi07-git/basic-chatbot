"""
Task 4: Basic Chatbot
-----------------------
A simple rule-based chatbot using only if-elif statements, functions,
and loops. No external libraries or file handling required.

Run:
    python basic_chatbot.py
"""


def get_response(user_input):
    """Return a predefined response based on simple keyword matching."""
    text = user_input.lower().strip()

    if text in ("hi", "hello", "hey"):
        return "Hello! How can I help you today?"

    elif "your name" in text:
        return "I'm a simple chatbot built with Python."

    elif "how are you" in text:
        return "I'm just a program, but I'm running well! How about you?"

    elif "time" in text:
        return "Sorry, I can't check the time yet — I don't use any libraries!"

    elif "help" in text:
        return "You can ask me about my name, how I'm doing, or just say hello/bye."

    elif text in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye! Have a great day."

    else:
        return "I'm not sure how to respond to that. Try asking for 'help'."


def chat():
    """Main loop that keeps the conversation going until the user exits."""
    print("Basic Chatbot (type 'bye' or 'quit' to exit)\n")

    while True:
        user_input = input("You: ")

        if not user_input.strip():
            continue

        response = get_response(user_input)
        print("Bot:", response)

        if user_input.lower().strip() in ("bye", "goodbye", "exit", "quit"):
            break


if __name__ == "__main__":
    chat()
