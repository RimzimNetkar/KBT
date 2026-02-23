import streamlit as st

st.title("basic calculator")

num1=st.number_input("enter your num 1")
num2=st.number_input("enter your num 2")

op=st.selectbox("choose operetion", ["add" , "sub","mul","div"])



if st.button("calculate"):

   

    if op == "add":
        st.write(num1 + num2)

    elif op =="sub":
        st.write(num1 - num2)

    elif op =="mul":
        st.write(num1 * num2)

    elif op =="div":
        if num2!=0:
            st.write(num1 / num2)

        else:
            st.write("can not divide by zero")