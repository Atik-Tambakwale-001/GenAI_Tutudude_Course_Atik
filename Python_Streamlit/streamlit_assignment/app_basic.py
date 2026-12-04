# import streamlit package by using pip install streamlit (within environment)
import streamlit as st
# Display Message tittle on web page
st.title("Welcome to Streamlit")

# create input name variable to store name using text input streamlit
name = st.text_input("Enter Your Name:")

# check button is click then print name with "Hello,"
if st.button("Greet Me"):
    st.write(f"Hello, {name}!")
