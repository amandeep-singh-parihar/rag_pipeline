from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os

os.system("cls")

load_dotenv()

prompt = PromptTemplate(
    template="generate 5 interesting fact about '{topic}'",
    input_variables=["topic"]
)

model = ChatOpenAI()

parser = StrOutputParser()

chain = prompt | model | parser

res = chain.invoke({"topic": "light"})
# print(res)

# this will give a graph look of the chain
# chain.get_graph().print_ascii()
