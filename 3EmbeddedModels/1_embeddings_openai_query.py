from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model = "text-embedding-3-small", dimensions=32)

res = embedding.embed_query("New Delhi is the capital of India")

print(str(res))