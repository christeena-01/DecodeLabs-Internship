print("=" * 40)
print(" STUDENT ASSISTANT CHATBOT")
print("=" * 40)
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower().strip()

    if user == "hello" or user == "hi" or user == "hey":
        print("Bot: Hello! Welcome to the Student Assistant Chatbot.")

    elif user == "how are you":
        print("Bot: I am doing well. Thank you for asking.")

    elif user == "what is your name":
        print("Bot: My name is Student Assistant Chatbot.")

    elif user == "who created you":
        print("Bot: I was created as a Python internship project.")

    elif user == "good morning":
        print("Bot: Good morning! Have a great day.")

    elif user == "good night":
        print("Bot: Good night! Take care.")

    elif user == "thank you" or user == "thanks":
        print("Bot: You are welcome.")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that command.")