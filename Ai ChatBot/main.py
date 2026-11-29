print("Welcome to your Super Ai")
print("You can ask me anything and I will try to help you. \n Type bye to exit from the chatbot")

# Chatbot Memory Creation [Dictionary of Responses]
responses={
    "Hye":"Hello! How can I assist you today?",
    "How are you?":"I'm just a program, but I'm functioning as expected! How can I help you?",
    "What is your name?":"I am your Super Ai chatbot, here to assist you!",
    "What is your business name?":"Our business name is Wafa & CO. We help businesses to grow and reach their goals. We provide a wide range of services to help you succeed in your business endeavors.",
    "What is your purpose?":"My purpose is to assist you with any questions or tasks you may have. I can provide information, answer queries, and help you with various topics.",
    "What is the meeting time?":"I'm sorry, but I don't have that information available."
}

i=1
while i !="bye":
    user_input=input("You: ")
    if user_input in responses:
        print("Super Ai: "+responses[user_input])
    elif user_input=="bye":
        print("Super Ai: Goodbye! Have a great day!")
        break
    else:
        print("Super Ai: I'm sorry, I don't have a response for that. Can you please ask something else?")