import streamlit as st
import requests
st.title("Sentiment analyzer")
review = st.text_area("Enter your review here:")
if st.button("Submit"):
    response = requests.post('http://localhost:5000/submit_review', json={'review': review})
    data=response.json()
    st.write(f"Sentiment: {data['sentiment']}")
    st.write(f"Score: {data['score']}")