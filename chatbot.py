print("🤖 Chatbot is running... (type 'bye' to quit)")

while True:
    user_input = input("You: ").lower()

    if user_input in ["hello", "hi", "hey"]:
        print("Bot: Hi! 👋 How can I help you today?")
    elif user_input in ["how are you", "how are you?"]:
        print("Bot: I'm fine, thanks! How about you?")
    elif user_input in ["bye", "goodbye", "exit"]:
        print("Bot: Goodbye! Have a nice day 😊")
        break
    else:
        print("Bot: Sorry, I don't understand that. Can you rephrase?")
