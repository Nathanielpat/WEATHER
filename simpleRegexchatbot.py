import re


def simple_chatbot():
    print("🤖 Chatbot: Hi! I'm RegexBot. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower()

        if re.search(r'\bbye\b', user_input):
            print("🤖 Chatbot: Goodbye! Have a great day! 👋")
            break

        elif re.search(r'\b(hi|hello|hey)\b', user_input):
            print("🤖 Chatbot: Hello there! How are you?")

        elif re.search(r'\b(how are you|how do you do)\b', user_input):
            print("🤖 Chatbot: I'm just code, but I'm doing great! 😄")

        elif re.search(r'\b(name)\b', user_input):
            print("🤖 Chatbot: I’m RegexBot — your pattern-powered friend!")

        elif re.search(r'\b(weather)\b', user_input):
            print("🤖 Chatbot: I can’t check the weather, but I hope it’s nice outside ☀️")

        elif re.search(r'\b(time)\b', user_input):
            from datetime import datetime
            print(
                f"🤖 Chatbot: The current time is {datetime.now().strftime('%H:%M:%S')}")

        elif re.search(r'\b(help|options|commands)\b', user_input):
            print("🤖 Chatbot: Try asking about the weather, time, or just say hi!")

        else:
            print("🤖 Chatbot: Sorry, I didn’t understand that. Can you rephrase?")


# Run the chatbot
simple_chatbot()
if __name__ == "__main__":
    simple_chatbot()