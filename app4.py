import streamlit as st

st.title("basic chatbot")
q=st.text_input("ask me anything")

if st.button("send"):
    st.write("you asked : ",q)
    st.write("i will reply soon")
