from langchain_community.vectorstores import FAISS

from rag.embeddings import get_embeddings


def load_registry_retriever():

    db = FAISS.load_local(
        "vectorstores/registry_db",
        get_embeddings(),
        allow_dangerous_deserialization=True
    )

    return db.as_retriever(
        search_kwargs={"k": 3}
    )


def load_policy_retriever():

    db = FAISS.load_local(
        "vectorstores/policy_db",
        get_embeddings(),
        allow_dangerous_deserialization=True
    )

    return db.as_retriever(
        search_kwargs={"k": 3}
    )


def load_technology_retriever():

    db = FAISS.load_local(
        "vectorstores/technology_db",
        get_embeddings(),
        allow_dangerous_deserialization=True
    )

    return db.as_retriever(
        search_kwargs={"k": 3}
    )


def load_catalog_retriever():

    db = FAISS.load_local(
        "vectorstores/catalog_db",
        get_embeddings(),
        allow_dangerous_deserialization=True
    )

    return db.as_retriever(
        search_kwargs={"k": 3}
    )