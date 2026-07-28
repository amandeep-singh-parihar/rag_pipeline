from langchain_community.document_loaders import PyPDFLoader
import os

os.system("cls")

file_path = "research.pdf"
loader = PyPDFLoader(file_path=file_path)

docs = loader.load()
print(docs[2].page_content)
