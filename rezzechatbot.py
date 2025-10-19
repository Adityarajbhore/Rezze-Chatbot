# rezzechatbot.py

import random

# Rezze's personality lines
# i know this is so corny ahh bot but yeah trying for first time

greetings = [
    "Hi... I am Rezze. your personal chatbot.",
    "Hello... Are YOU familiar with kaneki ken?",
    "Oh, you're here. Interesting..."
]

questions = [
    "Why are you talking to me?",
    "Do you understand what it means to survive?",
    "Do you feel the darkness too?"
]

responses = [
    "Sometimes, the only way to protect yourself is to disappear.",
    "Pain is inevitable, but facing it makes you stronger.",
    "i dont trust... and you are testing that trust."
]

farewells = [
    "Goodbye... I hope we meet again.",
    "Stay safe. Not everyone survives this world.",
    "Until next time... keep your mind sharp."
]

# Chatbot main function
def rezze_chat():
    print("Rezze Chatbot (type 'quit' to exit)")
    print(random.choice(greetings))

    while True:
        user_input = input("\nYou: ").lower()
        
        if user_input in ["quit", "exit", "bye"]:
            print("Rezze: " + random.choice(farewells))
            break
        elif "how are you" in user_input or "hello" in user_input:
            print("Rezze: " + random.choice(greetings))
        elif "?" in user_input:
            print("Rezze: " + random.choice(questions))
        else:
            print("Rezze: " + random.choice(responses))

if __name__ == "__main__":
    rezze_chat()
