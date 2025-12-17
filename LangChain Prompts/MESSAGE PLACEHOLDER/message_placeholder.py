from langchain_core.prompts import ChatPromptTemplate , MessagesPlaceholder

# chat template
chat_template = ChatPromptTemplate([
    ("system" ,"You are a helpful assistant."),
    MessagesPlaceholder(variable_name="chat_history"), # CONTEXT OF PREVIOUS MESSAGES
    ("human" , "{query}")
])


# load chat  history
chat_history = []
with open("MESSAGE PLACEHOLDER\chat_history.txt") as f:
    chat_history.extend(f.readlines())

# create prompts

prompt = chat_template.invoke({
    "chat_history": chat_history,
    "query":"Where is my refunds?"
})

print(prompt)