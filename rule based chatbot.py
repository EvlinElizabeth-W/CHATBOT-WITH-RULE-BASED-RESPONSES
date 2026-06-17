print("Chatbot: Hello! Type 'bye' to end the conversation.")

while True:
    user_input = input("You: ").lower()

    if user_input == "bye":
        print("Chatbot: Goodbye! Have a great day.")
        break

    elif "hello" in user_input or "hi" in user_input:
        print("Chatbot: Hi there! How can I help you?")

    elif "how are you" in user_input:
        print("Chatbot: I'm doing well, thank you for asking!")

    elif "your name" in user_input:
        print("Chatbot: I'm a simple rule-based chatbot.")

    elif "help" in user_input:
        print("Chatbot: I can answer simple questions like greetings, my name, and how I'm doing.")

    elif "thank you" in user_input or "thanks" in user_input:
        print("Chatbot: You're welcome!")

    else:
        print("Chatbot: Sorry, I don't understand that.")