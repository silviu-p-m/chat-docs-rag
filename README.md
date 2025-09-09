# Chat Docs RAG

Kleine Demo-App: eigene Docs hochladen (PDF/DOCX/XLSX), Embeddings bauen (FAISS + OpenAI) und Fragen mit Kontext beantworten. Export als PDF.

## Stack
Python · Streamlit · FAISS · OpenAI

## Run
```bash
pip install -r requirements.txt
cp .env.example .env   # Key eintragen
streamlit run src/app.py
