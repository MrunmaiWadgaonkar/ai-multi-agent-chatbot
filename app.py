import streamlit as st
from pipeline import run_pipeline

st.title("Multi-Agent AI Chatbot (Groq Powered)")

query = st.text_input("Ask something")

if st.button("Run AI Agents"):

    result = run_pipeline(query)

    st.subheader("Agent 1 — Query Analysis")
    st.write(result["analysis"])

    st.subheader("Agent 2 — Knowledge Retrieval")
    st.write(result["knowledge"])

    st.subheader("Agent 3 — Reasoning")
    st.write(result["reasoning"])

    st.subheader("Agent 4 — Draft Response")
    st.write(result["draft"])

    st.subheader("Agent 5 — Final Improved Answer")
    st.write(result["final"])
