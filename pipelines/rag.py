from retrieval.dense_retriever import DenseRetriever

from generation.ollama_generator import OllamaGenerator

query = input("\nAsk:\n")


retriever = DenseRetriever()


docs = retriever.retrieve(query)


generator = OllamaGenerator()


answer = generator.generate(query, docs)


print("\nANSWER\n")

print(answer)


print("\nSOURCES\n")


for d in docs:

    key = (d["repo"], d["path"])

    if key in seen:

        continue

    seen.add(key)

    print(f"{d['repo']}")

    print(f"{d['path']}")

    print()
