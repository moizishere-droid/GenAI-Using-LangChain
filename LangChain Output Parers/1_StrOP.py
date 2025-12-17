"""
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

model = ChatOpenAI()

# first prompt --> detail version
template1 = PromptTemplate(
    template="Write a detailed report on {topic}",
    input_variables=["topic"],
)


# second prompt --> summary version
template2 = PromptTemplate(
    template="Write a 5 lines summary on the following text /n  {text}",
    input_variables=["text"],
)


prompt1 = template1.format(topic="Black holes")
result1 = model.invoke(prompt1)

prompt2 = template2.format(text=result1.content)
result2 = model.invoke(prompt2)

print(result2.content)

"""


###########
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatOpenAI()

# first prompt --> detail version
template1 = PromptTemplate(
    template="Write a detailed report on {topic}",
    input_variables=["topic"],
)


# second prompt --> summary version
template2 = PromptTemplate(
    template="Write a 5 lines summary on the following text /n  {text}",
    input_variables=["text"],
)

parser = StrOutputParser()

chain = template1 | model | parser | template2 | model | parser

chain_result = chain.invoke({"topic": "Black holes"})

print(chain_result)