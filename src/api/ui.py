import os

import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

st.set_page_config(page_title="Retail Analytics RAG", layout="centered")
st.title("Retail Analytics RAG Assistant")
st.caption("Ask about policies/logistics (docs), Olist sales data (BigQuery SQL), or both.")

question = st.text_input(
    "Ask a business question:",
    placeholder="Which states have the highest late delivery rates, and why?",
)

if st.button("Ask", type="primary") and question.strip():
    with st.spinner("Thinking..."):
        try:
            resp = requests.post(
                f"{API_URL}/ask",
                json={"question": question.strip()},
                timeout=60,
            )
        except requests.RequestException as exc:
            st.error(f"Could not reach API at {API_URL}: {exc}")
            st.stop()

    if resp.status_code != 200:
        st.error(f"API error ({resp.status_code}): {resp.text}")
        st.stop()

    data = resp.json()

    col1, col2, col3 = st.columns(3)
    col1.metric("Route", data["route"].upper())
    col2.metric("Refused", "Yes" if data["refused"] else "No")
    col3.metric("Latency", f"{data['latency_ms']:.0f} ms")

    st.subheader("Answer")
    st.write(data["answer"])

    if data.get("sql"):
        with st.expander("SQL query & data", expanded=True):
            st.code(data["sql"], language="sql")
            if data.get("rows"):
                st.dataframe(data["rows"])

    if data.get("sources"):
        with st.expander(f"Document sources ({len(data['sources'])})"):
            for src in data["sources"]:
                score = src.get("rerank_score", src.get("score", 0.0))
                st.markdown(f"**`{src['chunk_id']}`** — {src['title']} *(score: {score:.3f})*")
                st.write(src["text"])
                st.divider()