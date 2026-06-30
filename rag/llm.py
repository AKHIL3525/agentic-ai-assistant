from langchain_openai import AzureChatOpenAI

from rag.config import (
    AZURE_API_KEY,
    AZURE_ENDPOINT,
    AZURE_API_VERSION,
    AZURE_CHAT_DEPLOYMENT
)


def get_llm():

    return AzureChatOpenAI(
        api_key=AZURE_API_KEY,
        azure_endpoint=AZURE_ENDPOINT,
        api_version=AZURE_API_VERSION,
        azure_deployment=AZURE_CHAT_DEPLOYMENT,
        temperature=0
    )