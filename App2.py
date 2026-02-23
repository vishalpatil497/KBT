import streamlit as st

# st.title("Hello, Streamlit!")
st.title("Welcome to your first Streamlit app.")

age = st.slider("Select your age", 1, 100)
city = st.selectbox("Select your city", ["Nashik", "Pune", "MUmbai","Delhi"])

if st.button("Submit"):
    st.write("Your age is ",age)
    st.write("Your city is ",city)

