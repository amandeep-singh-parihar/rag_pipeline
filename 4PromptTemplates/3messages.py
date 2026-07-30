from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

# from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

# model = ChatOpenAI()
model = ChatGoogleGenerativeAI(model="gemini-3.6-flash")

messages = [
    SystemMessage(content="You are a helpful assistent"),
    HumanMessage(content="Tell me about LangChain"),
]

result = model.invoke(messages)

messages.append(
    AIMessage(content=result.text)
)  # this will be results.content in the case of ChatOpenAI

print(messages)
