from langchain_community.document_loaders import CSVLoader
import os

os.system("cls")

loader = CSVLoader(file_path="Players.csv")

docs = loader.load()

print(docs[0].page_content)
