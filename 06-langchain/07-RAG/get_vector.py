from langchain.document_loaders import UnstructuredFileLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings.huggingface import HuggingFaceEmbeddings
from langchain.vectorstores import FAISS

def main():
    EMBEDDING_MODEL = "moka-ai/m3e-base"
    loader = UnstructuredFileLoader("clothes.txt")
    data = loader.load()
    print(f'documents:{len(data)}')

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=0)
    split_docs = text_splitter.split_documents(data)

    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

    db = FAISS.from_documents(split_docs, embeddings)

    db.save_local('./faiss/product')
    return split_docs


result = main()
print(result)
