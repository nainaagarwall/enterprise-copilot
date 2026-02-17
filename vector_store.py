import faiss
import numpy as np

index = None
stored_chunks = []


def build_index(embeddings, chunks):
    global index, stored_chunks

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)

    index.add(np.array(embeddings))
    stored_chunks = chunks


def search(query_embedding, top_k=3):
    distances, indices = index.search(query_embedding, top_k)
    return [stored_chunks[i] for i in indices[0]]
