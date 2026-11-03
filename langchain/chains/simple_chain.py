from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables from the .env file
load_dotenv()

# Initialize ChatGroq using the correct keyword argument and model name
model = ChatGroq(model="openai/gpt-oss-20b")

prompt = PromptTemplate(
    template='Generate 5 bad  facts about but sit should be in one line  {topic}',
    input_variables=['topic']
)

parser = StrOutputParser()


chain=prompt |  model | parser

result = chain.invoke({'topic':'football'})

print(result)


chain.get_graph().print_ascii()