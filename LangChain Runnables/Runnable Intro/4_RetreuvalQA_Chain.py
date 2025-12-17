from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

load_dotenv()

# Load the documents
loader = TextLoader("docs.txt")
documents = loader.load()

# Split the text
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
docs = text_splitter.split_documents(documents)

# Create embeddings + FAISS
embeddings = OpenAIEmbeddings()
vectorstore = FAISS.from_documents(docs, embeddings)

# Create retriever
retriever = vectorstore.as_retriever()

# Model
model = ChatOpenAI()

# Prompt
prompt = ChatPromptTemplate([
    ("system", "Use the following context to answer the question."),
    ("human", "Context:\n{context}\n\nQuestion: {question}")
])

# Build QA chain
qa_chain = (
    {
        "context": retriever,
        "question": RunnablePassthrough()
    }
    | prompt
    | model
)

# Query
query = "What are the key takeaways from the documents?"
answer = qa_chain.invoke(query)

print("Answer:", answer.content)

"""
EXPLANATION

✅ CODE 4 — Full RetrievalQA CHAIN (retriever → prompt → LLM)
What it does:
This is the professional, modular, scalable version of retrieval.
Load docs
Split docs
Embed docs
Store in vectorDB
Make retriever
Create a multi-input chain:
    context from retriever
    question from user
Prompt template assembles context + question
Sends everything to ChatGPT

This chain is dynamic:
The retriever runs every time you call the chain.
This is the correct LangChain-1.1+ Retrieval workflow.

Why it’s different from Code 2:
Code 2 = manual retrieval + manual prompt assembly
Code 4 = automatic retrieval inside a chain

Why it’s different from Code 3:
Code 3 = simple chain
Code 4 = chain that contains:
    retriever
    passthrough input
    prompt assembly
    model execution
    all wired together

Conceptual takeaway:
This is a pipeline.
You press the button, and the whole machine runs:
query → retrieve → assemble prompt → model → answer

This is what real RAG systems use.
"""