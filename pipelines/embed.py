import json

from embedding.ollama_embedding import OllamaEmbedder

with open("data/processed/chunks.json", encoding="utf-8") as f:

    chunks = json.load(f)


print(f"total chunks={len(chunks)}")


repo_limit = 30


sample = []

repo_count = {}


for chunk in chunks:

    repo = chunk["repo"]

    repo_count.setdefault(repo, 0)

    if repo_count[repo] < repo_limit:

        sample.append(chunk)

        repo_count[repo] += 1


chunks = sample


print(f"selected={len(chunks)}")


embedder = OllamaEmbedder()


vectors = embedder.embed(chunks)


embedder.save(vectors)


print(f"embedded={len(vectors)}")
