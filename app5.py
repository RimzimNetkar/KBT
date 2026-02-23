import streamlit as st

st.markdown("""
<style>
            .stButton > button
            {
            background-color:green;
            color:white;
            border-radius:50%;
            }
            .stTitle > title
            {
            background-color:green;
            }
</style>


""",unsafe_allow_html=True)



st.title("basic form")

name=st.text_input("enter name")
email=st.text_input("enter mail")
genser=st.radio("select your city", ["male","female","other"])


age=st.slider("select age", 1,100)
city=st.selectbox("select your city", ["delhi","mumbai","pune","nsk"])

if st.button("show details"):
    st.write("name : ",name)
    st.write("email : ",email)
    st.write("gender : ",name)
    st.write("age : ",age)
    st.write("city : ",city)
    