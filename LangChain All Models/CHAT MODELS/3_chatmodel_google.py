from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Initialize the Google Gemini chat model
chat_model = ChatGoogleGenerativeAI(
    model="gemini-1.5-pro",
    temperature=0.7,
    max_output_tokens=50  # increase tokens for longer output
)

# Ask a question
result = chat_model.invoke("What is the capital of Pakistan?")

# Print the response
print(result.text)
