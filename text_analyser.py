import streamlit as st
from textblob import  TextBlob

st.title("text analyser")

user_text=st.text_area("enter your text")

if st.button("analyzer sentiments"):
    blob = TextBlob(user_text)
    polarity=blob.sentiment.polarity
    subjectivity=blob.sentiment.subjectivity

    if polarity >0:
        st.success("it is positive")

    if polarity <0:
        st.error("it is negative")

    if polarity ==0:
        st.warning("it is neutral")

    if subjectivity ==0:
        st.success("it is a fact")

    else:
        st.warning("it is a opinion")
