from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

enbedding = OpenAIEmbeddings(model="text-embedding-3-small" , dimensions=32)

documents = [
    "hello world",
    "hi there",
    "greetings planet"
]

result = enbedding.embed_documents(documents)

print(str(result))