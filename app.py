import streamlit as st
import os
from extract import extract_txt
from clause_text import extract_clause, analyzer_entites
from risk_detect import risk_detect
from summarize import summarize_clauses
from QA_bot import answer_question

st.set_page_config(page_title="Smart Contract Analyzer", layout="wide")
st.title("📄 Smart Contract Analyzer")

uploaded_file = st.file_uploader("Upload a Contract (.docx or .pdf)", type=["docx", "pdf"])

if uploaded_file:
   
    with open("uploaded_contract." + uploaded_file.name.split('.')[-1], "wb") as f:
        f.write(uploaded_file.read())
    filepath = f.name

   
    text = extract_txt(filepath)
    if not text.strip():
        st.error("Failed to extract text from the document.")
    else:
        clauses = extract_clause(text)
        summaries = summarize_clauses(clauses)
        risks = risk_detect(clauses)

        st.subheader("📑 Clause Viewer")
        for title, content in clauses.items():
            with st.expander(f"📝 {title}"):
                st.write(content)
                st.markdown(f"**💡 Summary:** {summaries.get(title, 'No summary available')}")

                if title in risks:
                    st.warning(f"⚠️ Risky Keywords Found: {', '.join(risks[title]['risk_keywords'])}")

        st.subheader("🧠 Ask a Question")
        question = st.text_input("Type your question here:")
        if question:
            answer = answer_question(question, text)
            st.success(f"📌 Answer: {answer}")
