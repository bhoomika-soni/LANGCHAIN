from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(
    model='gpt-4.1-mini',
    temperature=0,
    max_completion_tokens=20
)

result = model.invoke("What's the capital of India")

print(result.content)

