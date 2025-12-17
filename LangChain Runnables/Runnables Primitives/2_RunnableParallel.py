from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_classic.schema.runnable import RunnableParallel , RunnableSequence

load_dotenv()

model = ChatOpenAI()
parser = StrOutputParser()

template_1 = PromptTemplate(
    template="Generate a tweet about {topic}",
    input_variables=["topic"]
)

template_2 = PromptTemplate(
    template="Generate a Linkdin post about {topic}",
    input_variables=["topic"]
)

parallel_chain = RunnableParallel(
    {
        "tweet": RunnableSequence(template_1 , model , parser),
        "linkdin": RunnableSequence(template_2 , model , parser)
    }
)

result = parallel_chain.invoke({"topic":"AI"})

print(result)