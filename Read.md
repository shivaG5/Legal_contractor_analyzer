# 🧠 Legal Contract Analyzer

A powerful NLP-based tool built with Streamlit to analyze legal contracts, identify missing and risky clauses, extract entities, and answer user questions using a chatbot interface.

## 🚀 Features

- 📄 Clause extraction from `.docx` files
- ❌ Detection of missing or risky clauses
- 🕵️ Named Entity Recognition (NER)
- 🤖 QA chatbot using Transformers
- 📊 JSON export of clause data
- 🧪 Summarization of individual clauses

## 💻 Tech Stack

- Python 3.11.9
- Streamlit
- spaCy
- HuggingFace Transformers
- Textract & python-docx
- PyTorch (CPU)
- PyPDF2

## 📂 How to Run

### 1. Clone this repository
```bash
git clone https://github.com/<shivaG5>/<Legal_contractor_analyzer>.git
cd NLP

## ✅To Create an virtual env
python -m venv contract-env
.\contract-env\Scripts\activate

## To install libraries
pip install -r requirements.txt

## to run-
Streamlit run app.py



