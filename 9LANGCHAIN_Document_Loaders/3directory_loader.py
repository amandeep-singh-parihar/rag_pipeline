from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
import os

os.system("cls")

loader = DirectoryLoader(
    path="pdfs",
    glob="*.pdf",
    loader_cls=PyPDFLoader
)


docs = loader.lazy_load()

for document in docs:
    print(document.metadata)



"""
+----------------------+-------------------------------+----------------------------------------------+
| Feature              | load()                        | lazy_load()                                  |
+----------------------+-------------------------------+----------------------------------------------+
| Loading Type         | Eager Loading                 | Lazy Loading                                 |
| Returns              | List[Document]                | Generator[Document]                          |
| Memory Usage         | Loads all documents at once   | Loads documents one by one                   |
| Processing           | Immediate                     | On demand                                    |
| Best For             | Small number of documents     | Large documents or many files                |
| Advantage            | Simple, everything available  | Memory efficient, supports streaming         |
| Common Use Case      | Small datasets                | Chunking, embedding, large-scale processing  |
+----------------------+-------------------------------+----------------------------------------------+
"""