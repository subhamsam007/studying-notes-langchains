from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


load_dotenv()


# Initialize ChatGroq using the correct keyword argument and model name
model = ChatGroq(model="openai/gpt-oss-20b")