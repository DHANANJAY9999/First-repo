import time

def basic_chatbot():
    print("ChatBot: Hello! I am a simple rule-based chatbot. You can start the conversation. Type 'bye' to exit.")
    
    # Predefined rules/replies (Key Concept: Dictionary for mapping)
    rules = {
        "hello": "Hi there! I'm a simple rule-based bot. How can I help you?",
        "hi": "Hello there!",
        "how are you": "I'm fine, thanks!",
        "what is your name": "I am a simple chatbot.",
        "bye": "Goodbye!",
        "how are you": "I'm doing great, thank you for asking! What about you?", # Lowercase
        "fine": "That's good to hear! Do you have any basic questions?", # Lowercase
        "thanks": "You're welcome! Is there anything else?", # Lowercase
        "thank you": "My pleasure! Let me know if you need anything else.", # Lowercase
        "goodbye": "Goodbye! Have a great day.", # Lowercase
    }
    while True: # Key Concept: loop
        user_input = input("You: ").lower().strip() # Key Concept: input

        if user_input == 'bye':
            print("ChatBot: Goodbye! Have a great day.")
            break # Exit the loop

        # Key Concept: if-elif (checking against predefined rules)
        if user_input in rules:
            print(f"ChatBot: {rules[user_input]}")
        
        # Checking for partial matches (optional refinement)
        elif "how are you" in user_input:
            print("ChatBot: I'm fine, thanks!")
        
        elif "Thanks" in user_input:
            print("ChatBot: You're welcome! Is there anything else?")
            
        elif "fine" in user_input:
            print("ChatBot: That's good to hear!")
            
        elif "hello" in user_input or "hi" in user_input:
            print("ChatBot: Hi there! I'm a simple rule-based bot. How can I help you?!")
        
        else:
            print("ChatBot: Sorry, I don't have a predefined reply for that. Try something like 'hello' or 'how are you'.")

# Start the chatbot
if __name__ == "__main__": # Key Concept: function
    basic_chatbot()