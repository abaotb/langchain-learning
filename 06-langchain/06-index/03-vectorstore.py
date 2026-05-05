from langchain_community.embeddings import QianfanEmbeddingsEndpoint
from langchain.text_splitter import CharacterTextSplitter
from langchain.vectorstores import Chroma

embed = QianfanEmbeddingsEndpoint()

with open('pku.txt',encoding='UTF-8') as f:
    text = f.read()
text_spliter = CharacterTextSplitter(chunk_size=100,chunk_overlap=0)
texts = text_spliter.split_text(text)
# print(texts)
docs = Chroma.from_texts(texts,embed)
print(docs.similarity_search('1937年发生了什么'))