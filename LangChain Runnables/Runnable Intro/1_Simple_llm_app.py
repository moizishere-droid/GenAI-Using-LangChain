from langchain_openai import OpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()
llm = OpenAI(temperature=0.7)

template = PromptTemplate(
    template="What is a good name for a company that makes {product}?",
    input_variables=["product"],
)

user_input = input("Enter a product: ")

formatted_prompt = template.format(product=user_input)

response = llm.invoke(formatted_prompt)

print(response)


"""
EXPLANATION

✅ CODE 1 — The baby version (single prompt → LLM → answer)
What it is:
One prompt.
One model call.
No chains.
No retrievers.
No embeddings.

Just “ask model a question.”
Example behavior:
You tell the model:  “What’s a good name for a company that makes shoes?”
It returns:  “StrideCraft Labs.”

Why it exists:  This is the simplest form of LLM usage.
Conceptual takeaway:  This is like texting an AI. Nothing more.
"""