from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

class VectorIndex:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.texts = []
        self.index = None

    def build(self, chunks):
        self.texts = chunks
        embeddings = self.model.encode(chunks)
        dim = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(np.array(embeddings))

    def search(self, query, top_k=5):
        q_emb = self.model.encode([query])
        _, idxs = self.index.search(np.array(q_emb), top_k)
        return [self.texts[i] for i in idxs[0]]
