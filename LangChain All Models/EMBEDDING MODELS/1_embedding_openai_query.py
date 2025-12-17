from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

enbedding = OpenAIEmbeddings(model="text-embedding-3-small" , dimensions=32)

result = enbedding.embed_query("Hello world")

print(str(result))