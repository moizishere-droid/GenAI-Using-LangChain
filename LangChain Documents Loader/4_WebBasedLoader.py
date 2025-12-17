from langchain_community.document_loaders import WebBaseLoader

url = "https://www.amazon.com/macbook/s?k=macbook"
loader = WebBaseLoader(url)

documents = loader.load()
#print(len(documents))
#print(documents[0].page_content)


######
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
model = ChatOpenAI()
parser = StrOutputParser()

template = PromptTemplate(
    template="Answer the FOllowing Question \n {question} from the following text {text}",
    input_variables=["question","text"]
)

chain = template | model | parser

result = chain.invoke({"question":"What is the price of Apple Macbook Air 2017?","text":documents[0].page_content})

print(result)