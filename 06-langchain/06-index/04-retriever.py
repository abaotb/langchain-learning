from langchain_community.embeddings import QianfanEmbeddingsEndpoint
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.document_loaders import TextLoader
from langchain.vectorstores import FAISS

embed = QianfanEmbeddingsEndpoint()

loader = TextLoader('pku.txt',"utf-8")
text =  loader.load()

text_spliter = CharacterTextSplitter(chunk_size=100,chunk_overlap=0)
texts = text_spliter.split_documents(text)
# print(texts)
db = FAISS.from_documents(texts,embed)
retriever = db.as_retriever()
print(retriever.get_relevant_documents('1937年发生了什么'))