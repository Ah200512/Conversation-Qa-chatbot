import os
from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

##prompt template
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that answers questions about the provided context."),
    ("user", "Question: {question}")
])

def generate_response(question,api_key,model,temperature,max_tokens):
    llm = ChatGroq(model=model, api_key=api_key, temperature=temperature, max_tokens=max_tokens)
    output_parser = StrOutputParser()
    chain=prompt_template | llm | output_parser
    answer = chain.invoke({"question": question})
    return answer
##streamlit app
st.title("Qa Chatbot")
api_key=st.sidebar.text_input("Enter yr Groq API Key here", type="password", value=os.getenv("GROQ_API_KEY", ""))
#drop down box for model selection
model=st.sidebar.selectbox("Select a model", ["llama-3.1-8b-instant", "llama-3.3-70b-versatile", "moonshotai/kimi-k2-instruct-0905"])
#add temperature and max tokens
temperature=st.sidebar.slider("Temperature", min_value=0.0, max_value=2.0, value=1.0, step=0.1)
max_tokens=st.sidebar.slider("Max Tokens", min_value=1, max_value=1000, value=500, step=1)
#checking true or false
question=st.text_input("Enter your question here")
if st.button("Generate Response"):
    if api_key:
        response=generate_response(question,api_key,model,temperature,max_tokens)
        st.write(response)
    else:
        st.write("Please enter your API key")