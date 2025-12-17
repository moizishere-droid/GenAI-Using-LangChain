from langchain_openai import OpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
model = OpenAI()

template = PromptTemplate(
    template="Geneate 5 interesting facts about {topic}.",
    input_variables=["topic"],
)

parser = StrOutputParser()

chain = template | model | parser

response = chain.invoke({"topic": "space exploration"})

print(response)