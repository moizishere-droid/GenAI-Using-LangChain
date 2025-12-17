# THIS LOADER CAN ONLY BE USED FOR PDF THAT HAS PURE TEXT NO SCAN NO LAYOUT
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("Simple-Linear-Regression.pdf")

documents = loader.load()

print(documents)

print(len(documents))

print(documents[1].page_content)
print(documents[2].metadata)