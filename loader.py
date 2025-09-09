import os
from PyPDF2 import PdfReader
from docx import Document
import pandas as pd

def extract_text_from_pdf(path):
    try:
        reader = PdfReader(path)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    except Exception:
        return ""

def extract_text_from_docx(path):
    try:
        doc = Document(path)
        return "\n".join(p.text for p in doc.paragraphs)
    except Exception:
        return ""

def extract_text_from_excel(path):
    try:
        dfs = pd.read_excel(path, sheet_name=None)
        text = ""
        for name, df in dfs.items():
            text += f"--- Blatt: {name} ---\n"
            text += df.to_string(index=False)
        return text
    except Exception:
        return ""

def load_documents_recursive(root_folder):
    docs = []
    for root, _, files in os.walk(root_folder):
        for file in files:
            if file.lower().endswith(('.pdf', '.docx', '.xlsx')):
                full_path = os.path.join(root, file)
                if file.lower().endswith('.pdf'):
                    text = extract_text_from_pdf(full_path)
                elif file.lower().endswith('.docx'):
                    text = extract_text_from_docx(full_path)
                elif file.lower().endswith('.xlsx'):
                    text = extract_text_from_excel(full_path)
                else:
                    continue
                if text.strip():
                    docs.append({
                        "source": full_path,
                        "text": text
                    })
    return docs
