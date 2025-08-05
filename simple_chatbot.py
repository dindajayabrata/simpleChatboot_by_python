print("Welcome , Type 'bye' to exit.")
while True:
    user_input = input("You: ").lower()
    if user_input == 'hello' or user_input == 'hi':
        print("Hello! How can I help you today?")
    elif user_input == 'how are you':
        print("I'm just a bot")
    elif user_input == 'what is your name':
        print("i am just a chatbot,And I am created by Jayabrata Dinda")
    elif user_input == 'bye':
        print("Goodbye! Have a nice day!")
        break
    elif 'your creator' in user_input:
        print("I was created by Jayabrata Dinda.")
    else:
        print("Bot: Sorry, I didn't understand that.")
