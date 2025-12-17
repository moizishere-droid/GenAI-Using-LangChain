from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser , ResponseSchema

load_dotenv()

model = ChatOpenAI()

schema = [
    ResponseSchema(name="facts_1", description="facts 1 about the topic"),
    ResponseSchema(name="facts_2", description="facts 2 about the topic"),
    ResponseSchema(name="facts_3", description="facts 3 about the topic"),
]

parser = StructuredOutputParser.from_response_schemas(schema)

template = PromptTemplate(
    template="Give 3 facts about the {topic} \n {format_instructions}",
    input_variables=["topic"],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)

chain = template | model | parser

result = chain.invoke({"topic": "Black holes"})

print(result)