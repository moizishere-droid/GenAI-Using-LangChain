from langchain_openai import OpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from pydantic import BaseModel, Field
from typing import Literal
from langchain_core.runnables import RunnableBranch , RunnableLambda


load_dotenv()
model = OpenAI()
parser = StrOutputParser()

class Feedback(BaseModel):
    sentiment: Literal["Positive", "Negative"] = Field(description="The sentiment of the feedback")

parser2 = PydanticOutputParser(pydantic_object=Feedback)

template_1 = PromptTemplate(
    template="Classify the sentiment of the following text as Positive, Negative: \n {feedback} \n {format_instructions}",
    input_variables=["feedback"],
    partial_variables={"format_instructions": parser2.get_format_instructions()}
)

classification_chain = template_1 | model | parser2


template_2 = PromptTemplate(
    template="Write an appreciative response to the following positive feedback: \n {feedback}",
    input_variables=["feedback"]
)

template_3 = PromptTemplate(
    template="Write an appreciative response to the following negative feedback: \n {feedback}",
    input_variables=["feedback"]
)

branch_chain = RunnableBranch(
    (lambda x: x.sentiment == "Positive", template_2 | model | parser),
    (lambda x: x.sentiment == "Negative", template_3 | model | parser),
    RunnableLambda(lambda _: (_ for _ in ()).throw(Exception("Sentiment not recognized")))
)

chain = classification_chain | branch_chain

response = chain.invoke({
        "feedback": "I'm really satisfied with my purchases and the customer service has been excellent!"
    })

print(response)