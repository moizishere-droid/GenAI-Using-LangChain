from langchain_text_splitters import CharacterTextSplitter

text = """
Introduction to Artificial Intelligence
Artificial Intelligence (AI) refers to the simulation of human intelligence in machines that are programmed to think and learn like humans. The field of AI has grown exponentially over the past few decades, transforming how we interact with technology and solve complex problems.
What is Artificial Intelligence?
Artificial intelligence is a branch of computer science that aims to create intelligent machines capable of performing tasks that typically require human intelligence. These tasks include visual perception, speech recognition, decision-making, language translation, and problem-solving. AI systems can analyze vast amounts of data, identify patterns, and make predictions or recommendations based on their findings.
History of AI
The concept of artificial intelligence dates back to ancient times with myths and stories of artificial beings. However, the modern field of AI began in the 1950s when computer scientists started exploring whether machines could think. In 1956, John McCarthy coined the term "artificial intelligence" at the Dartmouth Conference, which is considered the birthplace of AI as an academic discipline.
Types of Artificial Intelligence
"""
splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
    separator=" ",
)
result = splitter.split_text(text=text)
#print(result)

############################ 

# LOADER + SPLITTER
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter

loader = TextLoader("docs.txt")
result = loader.load()
splitter = CharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=0,
    separator=" ",
)
result_final = splitter.split_text(result[0].page_content) 
#print(result_final)
#print(result_final[0])
#print(len(result_final[0]))

############################ 

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter

loader = PyPDFLoader("Simple-Linear-Regression.pdf")
result = loader.load()
splitter = CharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=0,
    separator=" ",
)
result_final = splitter.split_documents(result) 
#print(len(result_final))
print(result_final)
#print(result_final[0])
print(result_final[0].page_content)
