from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
model = ChatOpenAI()


template_1 = PromptTemplate(
    template="Genearte me a detailed report on {topic}.",
    input_variables=["topic"]
)

template_2 = PromptTemplate(
    template="Fetch me the top 5 important points from this topic. \n {text}",
    input_variables=["text"]
)

parser = StrOutputParser()

# Both way will work
chain = template_1 | model | parser | template_2 | model | parser
#chain = template_1 | model | template_2 | model | parser

response = chain.invoke({"topic": "artificial intelligence"})

print(response)