from langchain_ollama import ChatOllama


class OllamaGenerator:

    def __init__(self, model="qwen3:4b"):

        self.llm = ChatOllama(model=model)

    def generate(self, query, docs):

        context = "\n\n".join([d["text"] for d in docs])

        prompt = f"""

Answer ONLY using context.

If answer not found:

say:
I don't know.


QUESTION:

{query}


CONTEXT:

{context}


ANSWER:

"""

        response = self.llm.invoke(prompt)

        return response.content
