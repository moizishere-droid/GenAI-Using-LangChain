from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter  # Fixed import
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()


# 1 --> Load a text file
loader = TextLoader("docs.txt")
documents = loader.load()

# 2 --> Split the text into smaller chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
docs = text_splitter.split_documents(documents)

# 3 + 4 --> Create embeddings and store in vectorDB
embeddings = OpenAIEmbeddings()
vectorstore = FAISS.from_documents(docs, embeddings)

# 5 --> Create a retriever 
retriever = vectorstore.as_retriever()

# User Query vectorstore
query = "Explain artificial intelligence"
retriever_docs = retriever.invoke(query)  # Fixed: use invoke() instead of _get_relevant_documents()

# Combine Retrieved text into a single  prompt
retriever_text = "\n".join([doc.page_content for doc in retriever_docs])

# Fixed: OpenAI class doesn't support gpt-3.5-turbo directly, use ChatOpenAI instead
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)

prompt = f"Based on the following text, answer the question: {query}\n\n{retriever_text}"
answer = llm.invoke(prompt)

print("Answer:", answer.content)

"""
EXPLANATION

✅ CODE 2 — Retrieval but WITHOUT chains (manual Retrieval → manual Prompt → LLM)
What it does:

Loads docs
Splits docs
Embeds docs
Stores in vectorDB
Retrieves relevant chunks
Manually builds a prompt using those retrieved chunks
Sends that prompt to ChatGPT
Prints answer


This is a manual RetrievalQA.
No LangChain chain framework.
No fancy operators.
You assemble everything yourself.

Why this code is different from Code 1:
This one lets the model use real documents instead of its own memory.
Code 1 = model answers from its pretraining.
Code 2 = model answers from your docs.

Conceptual takeaway:  This is like asking Google first (“retrieve docs”), then asking ChatGPT to read Google results and answer.
"""