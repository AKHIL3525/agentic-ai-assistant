from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.vectorstores import FAISS

from rag.embeddings import get_embeddings


PDFS = {
    "registry":
        "data/pdfs/sharp_model_registry.pdf",

    "policy":
        "data/pdfs/sharp_series_policy.pdf",

    "technology":
        "data/pdfs/sharp_technology_whitepaper.pdf",

    "catalog":
        "data/pdfs/AC-2026.pdf"
}


VECTORSTORES = {
    "registry":
        "vectorstores/registry_db",

    "policy":
        "vectorstores/policy_db",

    "technology":
        "vectorstores/technology_db",

    "catalog":
        "vectorstores/catalog_db"
}


def build_vectorstore(pdf_path, save_path):

    print(f"Loading {pdf_path}")

    loader = PyPDFLoader(pdf_path)

    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(
        documents
    )

    print(
        f"Created {len(chunks)} chunks"
    )

    embeddings = get_embeddings()

    db = FAISS.from_documents(
        chunks,
        embeddings
    )

    db.save_local(save_path)

    print(
        f"Saved to {save_path}"
    )


if __name__ == "__main__":

    for name in PDFS:

        build_vectorstore(
            PDFS[name],
            VECTORSTORES[name]
        )