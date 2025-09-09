import openai

openai.api_key = None  # wird in app.py gesetzt

def ask_gpt(question, index, metadata, top_k=5):
    question_emb = openai.embeddings.create(input=[question], model="text-embedding-3-small").data[0].embedding
    import numpy as np
    D, I = index.search(np.array([question_emb], dtype=np.float32), top_k)
    context = "\n\n".join(metadata[i]["text"] for i in I[0])

    prompt = f"""
Du bist ein Assistent mit Zugriff auf interne Dokumente. Beantworte die folgende Frage basierend auf dem Kontext:

Kontext:
{context}

Frage: {question}
Antwort:
"""
    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=500,
    )
    answer = response.choices[0].message.content

    sources = [metadata[i]["source"] for i in I[0]]
    return answer, sources
