from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

model = ChatOpenAI()

parse = JsonOutputParser()

template1 = PromptTemplate(
    template="Give me 5 facts about {topic} \n {format_instructions}",
    input_variables=["topic"],
    partial_variables={
        "format_instructions": parse.get_format_instructions()
    }
)

chain = template1 | model | parse

# WHY {} ? because there is no input variable in the first prompt
result = chain.invoke({"topic": "Black holes"})

print(result)