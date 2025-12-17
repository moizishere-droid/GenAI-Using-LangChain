from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

document = [
    Document(page_content="LangChain helps develpoer builds LLm application easily."),
    Document(page_content="Chroma is a vector database optimized for LLM based search."),
    Document(page_content="Embedding convert text into high dimentional vectors."),
    Document(page_content="OpenAI provides powerful embedding models."),
]

embedding_model = OpenAIEmbeddings()

vectorstore = Chroma.from_documents(
    documents=document,
    embedding=embedding_model,
    collection_name="my_collection",
)

retriever = vectorstore.as_retriever(kwargs={"k":2})

query = "What is Chroma used for?"
results = retriever.invoke(query)

for i,doc in enumerate(results):
    print(f"\n--- Result {i+1} ---")
    print(doc.page_content)