from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model = "text-embedding-3-small", dimensions=32)

documents = [
    "New Delhi is the capital of India",
    "Paris is the capital of France",
    "FC Barcelon is the club of spain"
]

res = embedding.embed_documents(documents)

print(str(res))