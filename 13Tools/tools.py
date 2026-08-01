from langchain_community.tools import DuckDuckGoSearchRun
import os

os.system("cls")

search_tool = DuckDuckGoSearchRun()

res = search_tool.invoke("when will GTA 6 launch?")

print("search from duckduckgo -> ", res)

print("*" * 200)
print("*" * 200)
from langchain_community.tools import ShellTool

shell_tool = ShellTool()

res = shell_tool.invoke("dir")

print("shell tool result -> ", res)

print("*" * 200)
print("*" * 200)
# Method 1
from langchain_core.tools import tool


@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b


res = multiply.invoke({"a": 3, "b": 5})
print(res)
print(multiply.name)
print(multiply.description)
print(multiply.args)

print(multiply.args_schema.model_json_schema())

print("*" * 200)
print("*" * 200)
# Method 2 - Using Structured Tool

from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field


class MultiplyInput(BaseModel):
    a: int = Field(description="The first number to add")
    b: int = Field(description="The second number to add")


def multiply_func(a: int, b: int) -> int:
    return a * b


multiply_tool = StructuredTool.from_function(
    func=multiply_func,
    name="multiply",
    description="Multiply two numbers",
    args_schema=MultiplyInput,
)
