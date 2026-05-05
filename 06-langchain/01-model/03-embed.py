from langchain_community.embeddings import QianfanEmbeddingsEndpoint

model =  QianfanEmbeddingsEndpoint()
print(model.embed_query('这是一个苹果'))
print(model.embed_documents(['这是一个苹果','这是一个桃子']))
