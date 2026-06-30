from rag.retrievers import load_policy_retriever

retriever = load_policy_retriever()


def policy_tool(query: str):

    docs = retriever.invoke(query)

    return "\n\n".join(
        doc.page_content
        for doc in docs
    )