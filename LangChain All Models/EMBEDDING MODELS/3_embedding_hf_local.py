from langchain_huggingface import HuggingFaceEmbeddings


enbedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

documents = [
    "hello world",
    "hi there",
    "greetings planet"
]

result = enbedding.embed_documents(documents)

print(str(result))