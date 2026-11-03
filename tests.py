from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables from the .env file
load_dotenv()

# Initialize ChatGroq using the correct keyword argument and model name
model = ChatGroq(model="openai/gpt-oss-20b")

while True:
    user_input = input("You: ")
    
    if user_input.strip().lower() == 'exit':
        break
        
    response = model.invoke(user_input)
    
    # Print the response inside the loop so you can see it immediately
    print(f"AI: {response.content}\n")