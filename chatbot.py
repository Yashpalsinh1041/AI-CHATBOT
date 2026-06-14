print("=== AI Chatbot ===")

while True:

    user = input("You: ").lower()

    if user in ["hello", "hi", "hey"]:
        print("Bot: Hello!")

    elif user == "how are you":
        print("Bot: I am doing great!")

    elif user == "your name":
        print("Bot: I am RuleBot.")

    elif user == "what is ai":
        print("Bot: AI means Artificial Intelligence.")

    elif user == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand.")