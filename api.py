from fastapi import FastAPI
import requests
import numpy as np

from read_pdf import load_pdfs
from chunk_text import chunk_text
from embeddings import create_embeddings, model
from vector_store import build_index, search


app = FastAPI()

print("Loading PDFs...")
text = load_pdfs()

print("Chunking...")
chunks = chunk_text(text)

print("Creating embeddings...")
embeddings = create_embeddings(chunks)

print("Building FAISS index...")
build_index(embeddings, chunks)

print("System Ready 🚀")


@app.get("/")
def root():
    return {"message": "Enterprise AI Copilot Running"}


@app.post("/ask")
def ask_question(question: str):

    query_embedding = model.encode([question])
    results = search(np.array(query_embedding))

    context = "\n".join(results)

    prompt = f"""
Use the context to answer:

Context:
{context}

Question:
{question}
"""

    response = requests.post(
        "http://ollama:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()
