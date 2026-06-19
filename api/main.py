from fastapi import FastAPI

from api.schemas import QueryRequest, QueryResponse

from retrieval.dense_retriever import DenseRetriever

from generation.ollama_generator import OllamaGenerator

app = FastAPI(title="RepoMind", version="1.0")


retriever = DenseRetriever()

generator = OllamaGenerator()


@app.get("/health")
def health():

    return {"status": "ok"}


@app.post("/query", response_model=QueryResponse)
def query(request: QueryRequest):

    docs = retriever.retrieve(request.query)

    answer = generator.generate(request.query, docs)

    sources = []

    for d in docs:

        sources.append({"repo": d["repo"], "path": d["path"]})

    return {"answer": answer, "sources": sources}
