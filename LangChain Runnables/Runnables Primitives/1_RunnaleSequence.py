from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_classic.schema.runnable import RunnableSequence

load_dotenv()

template_1 = PromptTemplate(
    template = "Write me a joke about {topic}",
    input_variables=["topic"]
)

template_2 = PromptTemplate(
    template = "Explain me the joke {text}",
    input_variables=["text"]
)

model = ChatOpenAI()
parser = StrOutputParser()

chain_1 = RunnableSequence(template_1 , model , parser)
result_1 = chain_1.invoke({"topic":"AI"})

chain_2 = RunnableSequence(template_1 , model , parser , template_2 , model , parser)
result_2 = chain_2.invoke({"topic":"Cricket"})