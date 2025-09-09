import openai
import numpy as np
import faiss
from tqdm import tqdm

openai.api_key = None  # wird in app.py gesetzt

EMBEDDING_MODEL = "text-embedding-3-small"  # günstiges kleines Modell

def get_embedding(text):
    response = openai.embeddings.create(
        input=[text],
        model=EMBEDDING_MODEL
    )
    return response.data[0].embedding

def split_into_chunks(text, chunk_size=500, overlap=50):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size - overlap):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)
    return chunks

def build_faiss_index(docs):
    dim = 1536
    index = faiss.IndexFlatL2(dim)
    metadata = []

    for doc in tqdm(docs, desc="Dokumente verarbeiten"):
        chunks = split_into_chunks(doc["text"])
        for chunk in chunks:
            emb = get_embedding(chunk)
            index.add(np.array([emb], dtype=np.float32))
            metadata.append({
                "text": chunk,
                "source": doc["source"]
            })
    return index, metadata
