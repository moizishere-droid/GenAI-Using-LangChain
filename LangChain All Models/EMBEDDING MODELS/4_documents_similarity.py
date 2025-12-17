from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

enbedding = OpenAIEmbeddings(model="text-embedding-3-large" , dimensions=300)

documents = [
    "The cat sits on the mat.",
    "Dogs are great pets.",
    "I love programming in Python.",
    "The sun is shining today."
]

query = "A feline is resting on a rug."

doc_embeddings = enbedding.embed_documents(documents)
query_embedding = enbedding.embed_query(query)

similarities = cosine_similarity([query_embedding], doc_embeddings)[0]
most_similar_idx = np.argmax(similarities)

print("All similarity scores:")
for idx, score in enumerate(similarities):
    print(f"Document: '{documents[idx]}' - Similarity Score: {score:.4f}")
