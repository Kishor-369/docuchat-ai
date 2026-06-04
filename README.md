# 📄 DocuChat AI — Intelligent Document Q&A

A **Retrieval-Augmented Generation (RAG)** chatbot built with **LangChain** and **Streamlit** that lets you upload documents and ask questions. The AI answers **only from your uploaded documents** — no hallucinations.

## ✨ Features

- **Multi-Format Support** — PDF, Word (.docx), Excel (.xlsx), CSV, and TXT files
- **AI-Powered RAG** — Semantic search with FAISS vector store + LLM-powered answers
- **Source Citations** — Every answer includes references to the exact document chunks used
- **Multi-Turn Chat** — Ask follow-up questions in a conversational interface
- **Premium UI** — Clean, modern light theme with smooth interactions

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Framework | Streamlit |
| RAG Pipeline | LangChain (LCEL) |
| Vector Store | FAISS |
| Embeddings | NVIDIA NIM API |
| LLM | NVIDIA NIM API |
| Document Parsing | PyPDF, docx2txt, pandas |

## 📁 Project Structure

```
├── app.py                  # Main Streamlit application
├── config.py               # Configuration & settings
├── rag_engine.py           # RAG pipeline (embeddings + FAISS + LLM)
├── document_processor.py   # Multi-format document parser
├── ui_components.py        # Premium UI components & CSS
├── requirements.txt        # Python dependencies
├── .streamlit/
│   └── config.toml         # Streamlit theme & settings
└── README.md
```

## 🚀 How to Run Locally

### 1. Clone & Setup
```bash
git clone <repo-url>
cd docuchat-ai
python -m venv venv
venv\Scripts\activate       # Windows
pip install -r requirements.txt
```

### 2. Configure Secrets
Create `.streamlit/secrets.toml`:
```toml
BASE_URL = "your-llm-api-base-url"
API_KEY = "your-api-key"
MODEL_NAME = "your-model-name"
```

### 3. Run
```bash
streamlit run app.py
```
Open **http://localhost:8501** in your browser.

## 🌐 Live Demo

This app is deployed on **Streamlit Community Cloud**. Access it directly in your browser — no installation needed.

## 🔐 Security

- API credentials are stored in **Streamlit Secrets** (never in source code)
- `.gitignore` prevents any secrets from being committed
- Documents are processed in-memory only — nothing is stored permanently
