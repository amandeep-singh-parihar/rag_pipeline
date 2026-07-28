from langchain_community.document_loaders.text import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
import os

os.system("cls")
load_dotenv()

model = ChatOpenAI()
parser = StrOutputParser()

file_path = "Python.txt"

prompt = PromptTemplate(
    template="Make a summary of 2 lines of the following \n {text}",
    input_variables=["text"],
)

loader = TextLoader(file_path=file_path, encoding="utf-8")
docs = loader.load()

# print(docs[0].page_content)
# print(docs[0].metadata)

chain = prompt | model | parser
res = chain.invoke({"text": docs[0].page_content})
print(res)
