from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()   

llm = HuggingFaceEndpoint(
    repo_id="TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF",
    task="text-generation",
)

# Initialize the HuggingFace chat model
chat_model = ChatHuggingFace(llm=llm)

# Ask a question
result = chat_model.invoke("What is the capital of Pakistan?")

# Print the response
print(result.content)
