from langchain_openai import AzureOpenAIEmbeddings

from rag.config import (
    AZURE_API_KEY,
    AZURE_ENDPOINT,
    AZURE_API_VERSION,
    AZURE_EMBEDDING_DEPLOYMENT
)

def get_embeddings():

    return AzureOpenAIEmbeddings(
        api_key=AZURE_API_KEY,
        azure_endpoint=AZURE_ENDPOINT,
        api_version=AZURE_API_VERSION,
        azure_deployment=AZURE_EMBEDDING_DEPLOYMENT
    )