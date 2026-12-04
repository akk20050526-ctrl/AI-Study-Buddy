import streamlit as st

st.title("AI Study Buddy")

st.write("Welcome to your personal AI learning assistant!")
question = st.text_input("Enter your study question:")

if question:
    st.write("You asked:", question)