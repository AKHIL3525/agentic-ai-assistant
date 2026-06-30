from rag.retrievers import load_technology_retriever

retriever = load_technology_retriever()


def technology_tool(query: str):

    docs = retriever.invoke(query)

    return "\n\n".join(
        doc.page_content
        for doc in docs
    )