from langchain_community.document_loaders import TextLoader

loader = TextLoader("docs.txt")
documents = loader.load()

# ALWAYS RETURN A LIST TYPE OBJECT
print(documents)

# ALWAYS RETURN A DOCUMENTS TYPE OBJECT
print(documents[0])

print(documents[0].page_content)
print(documents[0].metadata)


### EXTRACT TEXT AND SEND IT TO THE LLM MODEL
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
model = ChatOpenAI()
parser = StrOutputParser()

template = PromptTemplate(
    template="Write me a summary on the below topic \n {topic}",
    input_variables=["topic"]
)

chain = template | model | parser

result = chain.invoke({"topic":documents[0].page_content})

print(result)