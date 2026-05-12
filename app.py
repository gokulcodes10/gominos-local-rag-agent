import streamlit as st
from vector import retriever
from llm import chain

st.set_page_config(page_title="GOminos Pizza restaurant Local Review AI Agent")
st.title("GOminos Pizza Local Review AI Agent")

question = st.text_input(
    "I have all the past reviews of GOminos Pizza restaurant. Ask me anything related to the reviews and I will try to answer it for you."
)

if question:
    with st.spinner("Analyzing reviews..."):
        reviews = retriever.invoke(question)

        response = chain.invoke({
            "reviews": reviews,
            "question": question
        })

    st.subheader("Agent response")
    st.write(response)