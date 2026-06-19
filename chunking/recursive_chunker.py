import json
import os
import uuid

from langchain_text_splitters import RecursiveCharacterTextSplitter

from chunking.base import BaseChunker


class RecursiveChunker(BaseChunker):

    def __init__(self, chunk_size=700, chunk_overlap=100):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size, chunk_overlap=chunk_overlap
        )

    def chunk(self, documents):

        chunks = []

        for doc in documents:

            text = doc["text"]

            split = self.splitter.split_text(text)

            for i, c in enumerate(split):

                chunks.append(
                    {
                        "chunk_id": str(uuid.uuid4()),
                        "document_id": doc["id"],
                        "repo": doc["repo"],
                        "path": doc["path"],
                        "chunk_index": i,
                        "text": c,
                    }
                )

        return chunks

    def save(self, chunks):

        os.makedirs("data/processed", exist_ok=True)

        with open("data/processed/chunks.json", "w", encoding="utf-8") as f:

            json.dump(chunks, f, indent=2)
