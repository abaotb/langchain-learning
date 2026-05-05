from langchain_community.document_loaders import UnstructuredFileLoader, TextLoader

#loader = UnstructuredFileLoader('book.txt')
loader = TextLoader('book.txt')

docs = loader.load()
print(docs)
print(docs[0].page_content)