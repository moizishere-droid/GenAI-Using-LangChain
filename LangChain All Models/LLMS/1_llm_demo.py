from langchain_openai import OpenAI   # its help langchain to connect to OpenAI's language models
from dotenv import load_dotenv        # to load environment variables from a .env file


key = load_dotenv()                     # load the .env file and get the key


llm = OpenAI(model="gpt-3.5-turbo-instruct")    # create an instance of the OpenAI language model

result = llm.invoke("What is the capitalof Pakistan?")                  # invoke the model (this will use the API key from the .env file)

print(result)                           # print the result