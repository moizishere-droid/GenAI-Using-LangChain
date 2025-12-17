from langchain_community.document_loaders import DirectoryLoader , TextLoader

loader = DirectoryLoader(
    path="text file",
    glob="**/*.txt",
    loader_cls=TextLoader
)

documents = loader.load()

#print(len(documents))

#print(documents)

print(documents[0].page_content)
print(documents[0].metadata)
