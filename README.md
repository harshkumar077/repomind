# RepoMind

Production-style modular Retrieval Augmented Generation system.

Features:

- GitHub ingestion
- Recursive chunking
- Local embeddings
- Qdrant vector DB
- Dense retrieval
- Ollama generation
- FastAPI
- Streamlit UI

Architecture:

GitHub
→ Documents
→ Chunks
→ Embeddings
→ Qdrant
→ Retrieval
→ Generation

Run:

pip install -r requirements.txt

python -m uvicorn api.main:app --reload

streamlit run ui/app.py