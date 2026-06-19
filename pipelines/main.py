from ingestion.github_ingestor import (
    GithubIngestor
)


repos=[

"https://github.com/langchain-ai/langchain",

"https://github.com/qdrant/qdrant",

"https://github.com/fastapi/fastapi"

]


ingestor=GithubIngestor(
    repos
)


ingestor.ingest()