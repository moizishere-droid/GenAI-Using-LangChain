from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate ,load_prompt


load_dotenv()

st.header("Chat with OpenAI's GPT-4")

paper_input = st.selectbox("Select a paper:", ["llm", "nlp", "dl"])
style_input = st.selectbox("Select a style:", ["simple", "code", "math"])
length_input = st.selectbox("Select a size:", ["small", "medium", "large"])


template = load_prompt("explanation_prompt_template.json") # Load the saved prompt template reuable

prompt = template.format(
    paper=paper_input,
    style=style_input,
    length=length_input,
    validate_template=True, # Ensures all input variables are provided
)


if st.button("Summarizes"):
    llm = ChatOpenAI(model="gpt-4" , temperature=0)
    response = llm.invoke(prompt)
    st.text_area("Response:", value=response.content)