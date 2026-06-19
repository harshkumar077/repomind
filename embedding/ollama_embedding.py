import json
import os

from langchain_ollama import OllamaEmbeddings

from embedding.base import BaseEmbedder


class OllamaEmbedder(BaseEmbedder):

    def __init__(self, model="nomic-embed-text"):

        self.emb = OllamaEmbeddings(model=model)

    def embed(self, chunks):

        texts = [c["text"] for c in chunks]

        vectors = self.emb.embed_documents(texts)

        result = []

        for chunk, vector in zip(chunks, vectors):

            result.append({**chunk, "embedding": vector})

        return result

    def save(self, vectors):

        os.makedirs("data/embeddings", exist_ok=True)

        with open("data/embeddings/vectors.json", "w", encoding="utf-8") as f:

            json.dump(vectors, f)
