import streamlit as st
import os
from dotenv import load_dotenv
from loader import load_documents_recursive
from embedder import build_faiss_index, openai, EMBEDDING_MODEL
from chat import ask_gpt
from export import PDFExporter

import numpy as np

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

st.title("Interne Wissensdatenbank mit ChatGPT API")

if "index" not in st.session_state or "metadata" not in st.session_state:
    with st.spinner("Dokumente laden und verarbeiten..."):
        root_folder = r"C:\Users\silviu.moldovan\microcat-itservice.de\operating"
        docs = load_documents_recursive(root_folder)
        index, metadata = build_faiss_index(docs)
        st.session_state["index"] = index
        st.session_state["metadata"] = metadata
        st.success(f"{len(docs)} Dokumente verarbeitet.")

question = st.text_input("Frage an die Dokumentation")

if st.button("Frage stellen") and question.strip():
    with st.spinner("Antwort wird generiert..."):
        answer, sources = ask_gpt(question, st.session_state["index"], st.session_state["metadata"])
        st.markdown("### Antwort:")
        st.write(answer)
        st.markdown("### Quellen:")
        for src in sources:
            st.write(f"- {src}")

    if st.button("Antwort als PDF exportieren"):
        exporter = PDFExporter()
        exporter.add_question_answer(question, answer, sources)
        export_path = "antwort.pdf"
        exporter.output(export_path)
        with open(export_path, "rb") as f:
            st.download_button("Download PDF", f, file_name="antwort.pdf")
