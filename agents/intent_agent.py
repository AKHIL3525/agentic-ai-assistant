from pydantic import BaseModel
import warnings

from rag.llm import get_llm


class IntentResult(BaseModel):
    intent: str


llm = get_llm()


def intent_agent(query: str):

    structured_llm = llm.with_structured_output(
        IntentResult
    )

    prompt = f"""
Classify the customer query.

Valid intents:

technical_issue
warranty_claim
installation_request
spare_part_inquiry
general_information

Query:
{query}

Return only the intent.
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