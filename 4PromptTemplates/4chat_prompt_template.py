from langchain_core.prompts import ChatPromptTemplate

# from langchain_core.messages import HumanMessage, SystemMessage
# in this HumanMessage and SystemMessage, not works have to send it using tuplek
from dotenv import load_dotenv

chat_template = ChatPromptTemplate(
    [
        ("system", "You are a helpful {domain} expert"),
        ("human", "Explain in simple terms, what is {topic}"),
    ]
)

prompt = chat_template.invoke({"domain": "cricket", "topic": "Dusra"})

print(prompt)
