from rag.retrievers import (
    load_registry_retriever
)

retriever = load_registry_retriever()

docs = retriever.invoke(
    "Tell me about AH-X18PEV"
)

for i, doc in enumerate(docs):

    print("\n")
    print("=" * 50)

    print(f"Document {i+1}")

    print("=" * 50)

    print(doc.page_content)