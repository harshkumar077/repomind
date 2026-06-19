import json

from chunking.recursive_chunker import RecursiveChunker

with open("data/raw/docs.json", encoding="utf-8") as f:

    docs = json.load(f)


chunker = RecursiveChunker()


chunks = chunker.chunk(docs)


chunker.save(chunks)


print(f"generated {len(chunks)} chunks")
