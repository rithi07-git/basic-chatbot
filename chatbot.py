def get_response(user_input):
    """Return a predefined reply based on the user's input."""
    text = user_input.lower().strip()

    if text in ["hello", "hi", "hey"]:
        return "Hi!"
    elif text in ["how are you", "how are you?"]:
        return "I'm fine, thanks!"
    elif text in ["bye", "goodbye", "exit", "quit"]:
        return "Goodbye!"
    elif text in ["what is your name", "what's your name", "who are you"]:
        return "I'm a simple chatbot created in Python."
    elif text in ["thanks", "thank you"]:
        return "You're welcome!"
    elif text == "":
        return "Please say something."
    else:
        return "Sorry, I don't understand that. Try saying 'hello', 'how are you', or 'bye'."


def chat():
    """Run the chatbot loop until the user says bye/exit/quit."""
    print("Chatbot: Hi! I'm a simple chatbot. Type 'bye' to exit.")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("Chatbot: " + response)

        if user_input.lower().strip() in ["bye", "goodbye", "exit", "quit"]:
            break


if __name__ == "__main__":
    chat()
