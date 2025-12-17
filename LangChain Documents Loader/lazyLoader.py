from langchain_community.document_loaders import DirectoryLoader , TextLoader

loader = DirectoryLoader(
    path="text file",
    glob="**/*.txt",
    loader_cls=TextLoader
)

documents = loader.lazy_load()


for docs in documents:
    print(docs.metadata)