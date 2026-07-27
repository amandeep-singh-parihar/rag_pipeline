from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
import os
import json

os.system("cls")

load_dotenv()

model = ChatOpenAI()

parser = JsonOutputParser()

template = PromptTemplate(
    template="Give me the name, age, and city of a fictional person \n {format_instruction}",
    input_variables=[],
    partial_variables={"format_instruction": parser.get_format_instructions()},
)

"""
prompt1 = template.invoke(
    {}
)  # here the invoke always want a object even empty but needed

# print(prompt1)

res = model.invoke(prompt1)
final_res = parser.parse(res.content)
print(final_res)

"""

chain = template | model | parser

res = chain.invoke({})
print(res)

# data = json.dumps(final_res, indent=4)
# print(data)

# cons of json output parser -> it does not enforce schema
