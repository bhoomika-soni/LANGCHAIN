from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('7_langchain_document_loader/W5 - The Polite Scraper.pdf')

docs = loader.load()

# print(docs)
print(docs[0].page_content)
print(docs[1].metadata)