from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-5.6", temperature=1.5)

res = model.invoke("suggest a joke")

print(res.content)
