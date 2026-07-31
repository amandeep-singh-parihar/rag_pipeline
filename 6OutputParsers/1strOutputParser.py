from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os

os.system("cls")

load_dotenv()

model = ChatOpenAI()
# 1st prompt -> detailed prompt
template1 = PromptTemplate(
    template="write a detailed report on the {topic}",
    input_variables=["topic"]
)

# 2nd prompt -> summary
template2 = PromptTemplate(
    template="write a 5 line summary on the following text. /n {text}",
    input_variables=["text"],
)

"""
prompt1 = template1.invoke({"topic": "black hole"})
res = model.invoke(prompt1)

prompt2 = template2.invoke({"text": res.content})

res2 = model.invoke(prompt2)

print(res2.content)
"""

# using string output parsers you can use chain

parser = StrOutputParser()

chain = template1 | model | parser | template2 | model | parser

res = chain.invoke({"topic": "black hole"})

print(res)
