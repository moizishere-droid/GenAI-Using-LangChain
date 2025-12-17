from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatOpenAI()
parser = StrOutputParser()

template = PromptTemplate(
    template="Give me the name of the company for the product: {product}",
    input_variables=["product"]
)

chain = template | model | parser

user_input = input("Enter the name of the Product: ")

result = chain.invoke({"product": user_input})

print(result)

"""
EXPLANATION

✅ CODE 3 — The “pipe chain” (Prompt → Model → Parser)
What it does:
You define a chain:
template → model → parser

This is the clean, modern way in LangChain 1.0+.

Why it’s different from Code 1:
Code 1 calls the model directly.
Code 3 builds a chain:

template inserts variables
model generates answer
parser extracts clean text

Conceptual takeaway:
This is automated, reusable workflow.
If Code 1 is “do it manually,”
Code 3 is “build a tool that does it for you.”
"""