from rag.retrievers import load_catalog_retriever

retriever = load_catalog_retriever()


def catalog_tool(query: str):

    docs = retriever.invoke(query)

    return "\n\n".join(
        doc.page_content
        for doc in docs
    )
