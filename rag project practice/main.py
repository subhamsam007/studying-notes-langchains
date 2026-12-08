from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.document_loaders import TextLoader # from langchain.document_loaders import TextLoader for loading text files
from langchain_core.prompts import ChatPromptTemplate # from langchain.prompts import ChatPromptTemplate for creating chat prompts

# Load environment variables from the .env file
load_dotenv()

# Initialize ChatGroq using the correct keyword argument and model name
model = ChatGroq(model="openai/gpt-oss-20b")

data = TextLoader(r"C:\Users\Subham\Desktop\gen ai\New folder\rag project practice\document\notes.txt") # path to the text file
docs = data.load() # load the documents

# Create a chat prompt template
template=ChatPromptTemplate.from_messages([
    ("system", "You are Ai summarizer and also give words with not more tan 20 ."),
    ("user", "{data}")
])

prompt = template.format_prompt(data=docs[0].page_content) # format the prompt with the content of the first document

response = model.invoke(prompt.to_messages()) # invoke the model with the formatted prompt

print(f"AI: {response.content}\n") # print the response from the model