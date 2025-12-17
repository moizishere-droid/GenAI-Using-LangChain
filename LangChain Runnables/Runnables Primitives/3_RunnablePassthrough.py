from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_classic.schema.runnable import RunnableParallel , RunnableSequence , RunnablePassthrough

load_dotenv()

model = ChatOpenAI()
parser = StrOutputParser()

template_1 = PromptTemplate(
    template = "Write me a joke about {topic}",
    input_variables=["topic"]
)

template_2 = PromptTemplate(
    template = "Explain me the joke {text}",
    input_variables=["text"]
)

chain_1 = RunnableSequence(template_1 , model , parser)

chain_2 = RunnableParallel(
    {
        "joke" : RunnablePassthrough(),
        "explanation" : RunnableSequence(template_2 , model , parser)
    }
)

final_chain = RunnableSequence(chain_1 , chain_2)

result = final_chain.invoke({"topic":"AI"})

print(result)