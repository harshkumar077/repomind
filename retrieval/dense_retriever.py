from qdrant_client import (
    QdrantClient
)

from langchain_ollama import (
    OllamaEmbeddings
)


class DenseRetriever:


    def __init__(

        self,

        collection=
        "repo_chunks"

    ):

        self.collection=(
            collection
        )


        self.client=(

            QdrantClient(

                host=
                "localhost",

                port=
                6333

            )

        )


        self.emb=(

            OllamaEmbeddings(

                model=
                "nomic-embed-text"

            )

        )


    def retrieve(

        self,

        query,

        top_k=5

    ):


        query_vector=(

            self.emb
            .embed_query(
                query
            )

        )


        results=(

            self.client.query_points(

                collection_name=
                self.collection,

                query=
                query_vector,

                limit=
                top_k

            )

        )


        output=[]


        for r in results.points:


            output.append({

                "score":

                r.score,

                "repo":

                r.payload[
                    "repo"
                ],

                "path":

                r.payload[
                    "path"
                ],

                "text":

                r.payload[
                    "text"
                ]

            })


        return output