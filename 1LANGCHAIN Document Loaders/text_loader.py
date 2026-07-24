from langchain_community.document_loaders.text import TextLoader
import os

folder_path = "1LANGCHAIN Document Loaders"
file = os.listdir(folder_path)
for fileName in file:
    if fileName.lower().endswith(".txt"):
        file_path = os.path.join(folder_path, fileName)


loader = TextLoader(file_path=file_path, encoding="utf-8")
docs = loader.load()

print(docs[0].page_content)
print(docs[0].metadata)

