from langchain.text_splitter import  CharacterTextSplitter


text_splitter = CharacterTextSplitter(
    separator=' ',
    chunk_size=5,
    chunk_overlap=0
)


a = text_splitter.split_text('fdsfasfds fsaf fasdf')
print(a)