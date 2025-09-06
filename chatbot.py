import re

# Dictionary of patterns and responses
patterns = {
    r"(hi|hello|hey)": "Hi, how can I help you?",
    r"what is your name": "I am your Python Chatbot.",
    r"how are you": "I'm just a bot, but I'm doing great! Thanks for asking.",
    r"what is python": (
        "Python is a high-level, interpreted programming language.\n"
        "👉 It is easy to learn, beginner-friendly, and widely used in:\n"
        "- Web development\n"
        "- Data Science & Machine Learning\n"
        "- Automation & Scripting\n"
        "- Artificial Intelligence\n"
        "- Game Development\n"
        "It was created by Guido van Rossum in 1991."
    ),
    r"(bye|exit|quit)": "Goodbye! Have a nice day."
}

def chatbot_response(user_input):
    user_input = user_input.lower()

    for pattern, response in patterns.items():
        if re.search(pattern, user_input):
            return response
    return "I don’t understand."

if __name__ == "__main__":
    print("🤖 Python Chatbot (type 'exit' to quit)\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Bot: Goodbye! 👋")
            break
        reply = chatbot_response(user_input)
        print("Bot:", reply)
