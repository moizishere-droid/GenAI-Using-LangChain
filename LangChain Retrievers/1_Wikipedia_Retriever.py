from langchain_community.retrievers import WikipediaRetriever

retriever = WikipediaRetriever(
    top_k_results=2,
    lang="en",
)

query = "The geopolitical history of Pakistan and UAE from the perspective of a indian."

docs = retriever.invoke(query)

for i,doc in enumerate(docs):
    print(f"\n--- Result {i+1} ---")
    print(f"Content:\n{doc.page_content}...")