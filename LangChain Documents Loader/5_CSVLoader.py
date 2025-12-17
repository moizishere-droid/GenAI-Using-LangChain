from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(
    file_path="openfood.csv",
    encoding="latin-1"
)

documents = loader.load()

print(len(documents))
print(documents[0])