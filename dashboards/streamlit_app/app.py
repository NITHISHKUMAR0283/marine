import os
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://backend:8000")

st.set_page_config(page_title="FloatChat Dashboard", layout="wide")
st.title("FloatChat Dashboard")

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Float Metadata (sample)")
    try:
        res = requests.get(f"{API_URL}/data/floats", timeout=10)
        res.raise_for_status()
        st.dataframe(res.json())
    except Exception as e:
        st.error(f"Failed to load floats: {e}")

with col2:
    st.subheader("Ask FloatChat")
    question = st.text_area("Question", "What is around SF bay?")
    if st.button("Ask"):
        try:
            res = requests.post(f"{API_URL}/chat", json={"message": question}, timeout=20)
            res.raise_for_status()
            st.write(res.json().get("answer"))
        except Exception as e:
            st.error(f"Failed to ask: {e}")


