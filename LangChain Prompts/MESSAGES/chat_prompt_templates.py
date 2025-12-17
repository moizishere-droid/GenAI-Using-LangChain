from langchain_core.prompts import ChatPromptTemplate

chat_template = ChatPromptTemplate(
    [
        ("system", "You are an expert in {domain}."),
        ("user", "Please explain the topic of {topic} in simple terms."),
    ]
)

prompt = chat_template.format_prompt(
    domain="science",
    topic="quantum physics"
)

print(prompt)
