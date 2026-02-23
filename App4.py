import streamlit as st

st.title("Simple Chatboat")

Question = st.text_input("Ask me anything")

if st.button("Submit"):
    st.write("You asked: ",Question)
    st.write("Processing..., I will get back to you soon.")