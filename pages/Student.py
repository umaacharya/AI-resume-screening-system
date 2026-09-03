import streamlit as st
from utils.pdf_reader import extract_text

st.title("Student Portal")

st.text_input("Enter Your Name")

st.text_input("Enter Your Email")

st.file_uploader("Upload Resume (PDF)", type=["pdf"])