from pydantic import BaseModel
import warnings

from rag.llm import get_llm
from tools.registry_tool import registry_tool


class ProductInfo(BaseModel):
    model: str
    series: str
    capacity: str
    features: list[str]


llm = get_llm()


def product_agent(query: str):

    context = registry_tool(query)

    structured_llm = llm.with_structured_output(
        ProductInfo
    )

    prompt = f"""
You are a Sharp Product Specialist.

Use ONLY the information below.

Context:
{context}

Question:
{query}
"""

    with warnings.catch_warnings():
        warnings.filterwarnings(
            "ignore",
            message=r"Pydantic serializer warnings:.*",
            category=UserWarning,
        )
        result = structured_llm.invoke(
            prompt
        )

    return result