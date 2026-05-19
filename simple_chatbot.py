print("🤖 Chatbot: Hello! I am a simple chatbot. Type 'exit' to stop the chat.")

# This loop keeps the chatbot running continuously
while True:
    # Taking input from you and converting it to lowercase
    user_input = input("You: ").lower()

    # Condition to exit the chat
    if user_input == "exit" or user_input == "bye":
        print("🤖 Chatbot: Goodbye! Have a great day!")
        break # This stops the loop
        
    # Standard conversation checks
    elif "hello" in user_input or "hi" in user_input:
        print("🤖 Chatbot: Hello! How can I help you today?")
        
    elif "how are you" in user_input:
        print("🤖 Chatbot: I am doing great! Thanks for asking. How are you?")
        
    elif "your name" in user_input:
        print("🤖 Chatbot: My name is Python Bot. I am your assistant.")
        
    elif "good" in user_input or "fine" in user_input:
        print("🤖 Chatbot: That is wonderful to hear!")
        
    # Default response if the input doesn't match any keyword
    else:
        print("🤖 Chatbot: Interesting! Tell me more about it.")
