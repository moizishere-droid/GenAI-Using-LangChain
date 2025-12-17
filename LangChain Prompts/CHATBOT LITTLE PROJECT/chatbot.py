from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate ,load_prompt
from langchain_core.messages import (HumanMessage, SystemMessage, AIMessage)


load_dotenv()
model = ChatOpenAI()

# FIRST WAY --> NORMAL CHATBOT
"""
# THE PROBLEM WITH THIS APPROACH IS THAT EVERY TIME WE RUN THE SCRIPT,
# WE HAVE TO REDEFINE THE PROMPT TEMPLATE. ITS UNABLETO REMEMBER
# PREVIOUSLY DEFINED TEMPLATES ACROSS SESSIONS.
while True:
    input_text = input("You: ")
    if input_text.lower() in ["exit", "quit"]:
        print("Exiting the chat. Goodbye!")
        break
    response = model.invoke(input_text)
    print(f"AI: {response.content}")
"""

# SECOND WAY --> CHATBOT WITH CHAT HISTORY
"""
# NOW THIS ALSO HAS A PROBLEM THAT IT DOES NOT KEEP TRACK OF THE CONVERSATION HISTORY.
# WE NEED TO MAINTAIN THE CONTEXT OF THE CONVERSATION.
chat_history = []
def chat_with_model(user_input):
    chat_history.append(f"{user_input}")
    combined_input = "\n".join(chat_history)
    response = model.invoke(combined_input)
    chat_history.append(f"{response.content}")
    return response.content

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the chat. Goodbye!")
        break
    response_content = chat_with_model(user_input)
    print(f"AI: {response_content}")

print(chat_history)
"""

# THIRD WAY --> CHATBOT WITH CHAT HISTORY AS WELL AS MESSAGES LABELS CONTEXT
chat_history = [
    SystemMessage(content="You are a helpful assistant.")
]

def chat_with_model(user_input):
    chat_history.append(HumanMessage(content=user_input))
    response = model.invoke(chat_history)
    chat_history.append(AIMessage(content=response.content))
    return response.content

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the chat. Goodbye!")
        break
    response_content = chat_with_model(user_input)
    print(f"AI: {response_content}")
print(chat_history)