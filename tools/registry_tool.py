from rag.retrievers import load_registry_retriever

retriever = load_registry_retriever()


def registry_tool(query: str):

    docs = retriever.invoke(query)

    return "\n\n".join(
        doc.page_content
        for doc in docs
    )