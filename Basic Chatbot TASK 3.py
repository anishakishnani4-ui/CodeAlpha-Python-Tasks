# Basic Chatbot

def chatbot():
    print("===================================")
    print("        Welcome to My Chatbot")
    print("Type 'bye' to end the chat.")
    print("===================================")

    while True:
        user = input("\nYou: ").lower()

        if user == "hello" or user == "hi":
            print("Bot: Hi! How can I help you?")

        elif user == "how are you":
            print("Bot: I'm fine, thanks! How are you?")

        elif user == "what is your name":
            print("Bot: My name is Python Chatbot.")

        elif user == "who created you":
            print("Bot: I was created using Python.")

        elif user == "thank you" or user == "thanks":
            print("Bot: You're welcome!")

        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

# Run the chatbot
chatbot()