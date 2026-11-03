from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


load_dotenv()


# Initialize ChatGroq using the correct keyword argument and model name
model = ChatGroq(model="openai/gpt-oss-20b")

prompt1 = PromptTemplate(
    template='Generate 2 reports about but it should be in one line  and also with headng india and when this end write thank you  {topic}',
    input_variables=['topic']
)
prompt2 = PromptTemplate(
    template='Generate a 5 pointer summary from the following text in next line but start with a heading for japan  and in the end write arigato\n {text}',
    input_variables=['tropic']
)

parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser

result = chain.invoke({'topic': 'Unemployment in India'},{'tropic': ''})

print(result)
