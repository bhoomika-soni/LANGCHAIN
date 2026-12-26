from langchain_community.document_loaders import TextLoader

loader = TextLoader('7_langchain_document_loader/cricket.txt', encoding='utf-8')

docs = loader.load()

print(docs)