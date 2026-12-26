from langchain_community.document_loaders import TextLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

loader = TextLoader('7_langchain_document_loader/cricket.txt', encoding='utf-8')

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

prompt = PromptTemplate(
    template='Write a summary for the following {poem}',
    input_variables=['poem']
)

parser = StrOutputParser()

docs = loader.load()

print(docs)
print(type(docs))
print(len(docs))
print(docs[0].page_content)
print(docs[0].metadata)

chain = prompt | model | parser
res = chain.invoke({'poem': docs[0].page_content})
print(res)