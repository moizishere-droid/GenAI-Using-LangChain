from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

load_dotenv()

model = ChatOpenAI()


class Person(BaseModel):
    name: str = Field(description="The name of the person")
    age: int = Field(description="The age of the person" , gt=18)
    city: str = Field(description="The city where the person lives")

parser = PydanticOutputParser(pydantic_object=Person)

template1 = PromptTemplate(
    template="Give me the name , age and city of a fictinal {place} person \n {format_instructions}",
    input_variables=["place"],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)

chain = template1 | model | parser

result = chain.invoke({"place": "Pakistani"})

print(result)