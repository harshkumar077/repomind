from retrieval.dense_retriever import DenseRetriever

query = input("\nAsk:\n")


retriever = DenseRetriever()


results = retriever.retrieve(query)


print("\nRESULTS\n")


for i, r in enumerate(results):

    print("\n", "=" * 30)

    print(f"\nRank {i+1}")

    print("\nRepo:", r["repo"])

    print("\nScore:", r["score"])

    print("\nPath:", r["path"])

    print("\nText:\n")

    print(r["text"][:700])
