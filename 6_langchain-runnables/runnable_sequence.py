from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough, RunnableBranch, RunnableLambda

load_dotenv()


prompt = PromptTemplate(
    template = 'Write a joke about {topic}',
    input_variables=['topic']
)

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

parser = StrOutputParser()

prompt2 = PromptTemplate(
    template= 'Explain the following joke {text}',
    input_variables=['text']
)

chain = RunnableSequence(prompt, model, parser, prompt2, model, parser)
result = chain.invoke({'topic':'AI'})
print(result)
