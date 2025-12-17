from langchain_experimental.text_splitter import SemanticChunker
from langchain_openai.embeddings import OpenAIEmbeddings
from dotenv import load_dotenv

text = """Artificial intelligence is used in healthcare to help diagnose diseases.
Doctors use AI models to analyze medical images and patient data.

Machine learning is also widely used in finance.
Banks use ML to detect fraud and assess credit risk.

Deep learning is a subset of machine learning.
It uses neural networks with many layers
"""

load_dotenv()

splitter = SemanticChunker(
    OpenAIEmbeddings(),
    breakpoint_threshold_type="standard_deviation",
    breakpoint_threshold_amount=1
)

docs = splitter.create_documents([text])

print(len(docs))
print(docs[2])
