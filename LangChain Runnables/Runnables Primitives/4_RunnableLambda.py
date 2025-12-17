from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_classic.schema.runnable import RunnableParallel, RunnableSequence, RunnablePassthrough, RunnableLambda

load_dotenv()

model = ChatOpenAI()
parser = StrOutputParser()

template = PromptTemplate(
    template = "Write me a joke about {topic}",
    input_variables=["topic"]
)

chain_1 = RunnableSequence(template , model , parser)

def no_of_words(joke):
    return len(joke.split())

chain_2 = RunnableParallel(
    {
        "joke": RunnablePassthrough(),
        "Total no of words in joke: ": RunnableLambda(no_of_words)
    }
)

final_chain = RunnableSequence(chain_1 , chain_2)

result = final_chain.invoke({"topic":"Cricket"})

print(result)