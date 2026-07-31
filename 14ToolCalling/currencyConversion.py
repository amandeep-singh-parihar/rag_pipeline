from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.tools import tool, InjectedToolArg
from langchain_core.messages import HumanMessage
import requests
from typing import Annotated
import os
import json

os.system("cls")
load_dotenv()

CURRENCY_API_KEY = os.getenv("CURRENCY_API_KEY")


# tool creation


@tool
def get_conversion_factor(base_currency: str, target_currency: str) -> float:
    """
    This function fetches the currency conversion factor between the base_currency and target_currency
    """
    url = f"https://v6.exchangerate-api.com/v6/{CURRENCY_API_KEY}/pair/{base_currency}/{target_currency}"

    response = requests.get(url)

    return response.json()


res = get_conversion_factor.invoke({"base_currency": "USD", "target_currency": "INR"})
# print(res)


@tool
def convert(
    base_currency_value: int, conversion_rate: Annotated[float, InjectedToolArg]
) -> float:
    """
    Give a currecy conversion rate, this function calculates the targat currecy value from a given base currency value
    """

    return base_currency_value * conversion_rate


# res = convert.invoke({"base_currency_value":10, "conversion_rate": 97.007})
# print(res)


# tool Binding

llm = ChatOpenAI()

llm_with_tools = llm.bind_tools([get_conversion_factor, convert])

messages = [
    HumanMessage(
        content="What is the conversion factor between USD and INR, and based on that can you convert 10 usd to inr"
    )
]

ai_message = llm_with_tools.invoke(messages)

messages.append(ai_message)

# print(ai_message.tool_calls)

for tool_call in ai_message.tool_calls:
    # execute the 1 tool and get the conversion rate
    if tool_call["name"] == "get_conversion_factor":
        tool_message1 = get_conversion_factor.invoke(tool_call)
        conversion_rate = json.loads(tool_message1.content)["conversion_rate"]
        messages.append(tool_message1)

    # execute the 2 tool and get the conversion rate from the tool 1
    if tool_call["name"] == "convert":
        # fetch the current argument
        tool_call["args"]["conversion_rate"] = conversion_rate
        tool_message2 = convert.invoke(tool_call)
        messages.append(tool_message2)

# print(messages)


res = llm_with_tools.invoke(messages)
print(res.content)
