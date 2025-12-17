from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser


# ONE
ChatOpenAI.invoke()
ChatOpenAI.batch()
ChatOpenAI.stream()

# TWO
StrOutputParser.invoke()
StrOutputParser.batch()
StrOutputParser.stream()
