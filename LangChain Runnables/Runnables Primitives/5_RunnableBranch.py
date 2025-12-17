from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_classic.schema.runnable import RunnableParallel, RunnableSequence, RunnablePassthrough, RunnableLambda, RunnableBranch

load_dotenv()

model = ChatOpenAI()
parser = StrOutputParser()

template_1 = PromptTemplate(
    template = "Genearate me a detail report on {topic}",
    input_variables=["topic"]
)
template_2 = PromptTemplate(
    template = "Summarize the following \n {text}",
    input_variables=["text"]
)

report_geneartion_chain = RunnableSequence(template_1 , model , parser)

branch_chain = RunnableBranch(
    (lambda x: len(x.split())>50 , RunnableSequence(template_2,model,parser)),
    RunnablePassthrough()
)

final_chain = RunnableSequence(report_geneartion_chain , branch_chain)

result = final_chain.invoke({"topic":"Education"})

print(result)