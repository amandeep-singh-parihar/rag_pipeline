from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
import os

load_dotenv()

# print("HF_TOKEN:", os.getenv("HF_TOKEN"))
# print("HUGGINGFACEHUB_API_TOKEN:", os.getenv("HUGGINGFACEHUB_API_TOKEN"))

embedding = HuggingFaceEmbeddings(model="sentence-transformers/all-MiniLM-L6-v2")

text = "Paris is the capit of France"

res = embedding.embed_query(text)
print(str(res))
