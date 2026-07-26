"""
What is PydanticOutputParser in LangChain?
PydanticOutputParser is a structured output parser in LangChain that uses Pydantic models to
enforce schema validation when processing LLM responses.

Why Use PydanticOutputParser?

Strict Schema Enforcement - Ensures that LLM responses follow a well-defined structure.
Type Safety - Automatically converts LLM outputs into Python objects.
Easy Validation - Uses Pydantic's built-in validation to catch incorrect or missing data.
Seamless Integration - Works well with other LangChain components.
"""

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
import os

os.system("cls")

load_dotenv()

model = ChatOpenAI()


class person(BaseModel):
    name: str = Field(description="Name of the person")
    age: int = Field(gt=18, description="age of the person")
    city: str = Field(description="name of the city the person belongs to")


parser = PydanticOutputParser(pydantic_object=person)

template = PromptTemplate(
    template="generate the name, age, city of the fictional {place} person \n {format_instruction}",
    input_variables=["place"],
    partial_variables={"format_instruction": parser.get_format_instructions()},
)

# prompt = template.invoke({"place": "indian"})

# res = model.invoke(prompt)

# final_res = parser.parse(res.content)

chain = template | model | parser
final_res = chain.invoke({"place": "argentine"})
print(final_res)
