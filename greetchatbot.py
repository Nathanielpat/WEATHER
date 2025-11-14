import re
import random

# Define a dictionary with intents and responses
intents = {
    'greeting': ['hello', 'hi', 'hey'],
    'goodbye': ['bye', 'see you later'],
    'thanks': ['thank you', 'thanks']
}

responses = {
    'greeting': ['Hello! How can I assist you?', 'Hi there! What\'s up?', 'Hey! How are you?'],
    'goodbye': ['See you later!', 'Bye! Have a great day!', 'Goodbye!'],
    'thanks': ['You\'re welcome!', 'No problem!', 'Anytime!']
}


def match_intent(message):
    for intent, patterns in intents.items():
        for pattern in patterns:
            if re.search(pattern, message, re.IGNORECASE):
                return intent
    return None


def get_response(intent):
    return random.choice(responses[intent])


def chatbot(message):
    intent = match_intent(message)
    if intent:
        return get_response(intent)
    else:
        return "I didn't understand that. Can you please rephrase?"


# Test the chatbot
while True:
    message = input("You: ")
    if message.lower() == "quit":
        break
    print("Chatbot: ", chatbot(message))
