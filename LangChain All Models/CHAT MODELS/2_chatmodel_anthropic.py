from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

chat_model = ChatAnthropic(model="claude-2" , temperature=0.7 , max_completion_tokens=10)

result = chat_model.invoke("Write a 5 line poem on cricket")

print(result.content)