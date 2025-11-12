import re

def chatbot_response(user_input):
    """
    This function processes the user's input and returns a response based on predefined rules.
    It uses pattern matching with regular expressions for more flexible query identification.
    """
    user_input = user_input.lower().strip()  # Normalize input: lowercase and remove extra spaces
    
    # Rule 1: Greeting
    if re.search(r'\b(hi|hello|hey|greetings)\b', user_input):
        return "Hello! How can I help you today?"
    
    # Rule 2: How are you?
    elif re.search(r'how are you|how\'s it going|what\'s up', user_input):
        return "I'm just a chatbot, but I'm doing great! How about you?"
    
    # Rule 3: Weather query (simple example)
    elif re.search(r'weather|forecast', user_input):
        return "I'm sorry, I don't have real-time weather data, but it's always sunny in the digital world!"
    
    # Rule 4: Help or information
    elif re.search(r'help|what can you do|info', user_input):
        return "I can respond to greetings, tell you how I'm doing, talk about the weather, or say goodbye. Try asking me something!"
    
    # Rule 5: Goodbye
    elif re.search(r'\b(bye|goodbye|see you|exit|quit)\b', user_input):
        return "Goodbye! Have a great day."
    
    # Default response
    else:
        return "I'm sorry, I don't understand that. Can you try rephrasing?"

def run_chatbot():
    """
    Runs the chatbot in a loop until the user says goodbye.
    """
    print("Chatbot: Hello! Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input)
        print(f"Chatbot: {response}")
        if re.search(r'\b(bye|goodbye|see you|exit|quit)\b', user_input.lower()):
            break

# To start the chatbot:
run_chatbot()
