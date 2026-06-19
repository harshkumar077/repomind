import json

from storage.qdrant_store import QdrantStore

with open("data/embeddings/vectors.json", encoding="utf-8") as f:

    vectors = json.load(f)


store = QdrantStore()


store.upsert(vectors)
