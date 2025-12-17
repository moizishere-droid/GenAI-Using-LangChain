from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel


load_dotenv()
model_1 = ChatOpenAI()
model_2 = ChatOpenAI()


template_1 = PromptTemplate(
    template = "Genearte short and simple notes from the following text: \n {text}",
    input_variables=["text"]
)

template_2 = PromptTemplate(
    template="Genearte 5 short question answer from the following text: \n {text}",
    input_variables=["text"]
)

template_3 = PromptTemplate(
    template="Merge the provided notes and quiz into a single documents : \n notes --> {notes} quiz --> {quiz}",
    input_variables=["notes", "quiz"]
)

parser = StrOutputParser()


parallel_chain = RunnableParallel(
    {
        "notes": template_1 | model_1 | parser,
        "quiz": template_2 | model_2 | parser,
    }
)

merge_chain = template_3 | model_1 | parser

chain = parallel_chain | merge_chain

response = chain.invoke(
    {
        "text": "Artificial intelligence (AI) refers to the simulation of human intelligence in machines that are programmed to think and learn. These intelligent machines can perform tasks that typically require human intelligence, such as visual perception, speech recognition, decision-making, and language translation. AI can be categorized into two main types: narrow AI, which is designed for specific tasks, and general AI, which possesses the ability to perform any intellectual task that a human can do. The development of AI has led to significant advancements in various fields, including healthcare, finance, transportation, and entertainment. However, it also raises ethical concerns regarding privacy, job displacement, and the potential for autonomous weapons. As AI continues to evolve, it is crucial to ensure that its development and deployment are guided by ethical principles and regulations to maximize its benefits while minimizing potential risks."
    }
)

print(response)