from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# result = model.invoke()

# print(result.content)
st.header('Research Tool')
user_input = st.text_input('Enter you Prompt')

if st.button('Summarise'):
    if user_input:
        result = model.invoke(user_input)
        st.markdown(result.text)
    else:
        st.warning("Please enter a prompt")