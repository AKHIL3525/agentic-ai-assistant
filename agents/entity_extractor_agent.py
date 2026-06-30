import warnings

from rag.llm import get_llm

llm = get_llm()


from pydantic import BaseModel


class QueryEntities(BaseModel):

    model_number: str | None = None

    part_name: str | None = None

    city: str | None = None

    customer_name: str | None = None

    appointment_date: str | None = None

    appointment_time: str | None = None

    product_type: str | None = None


structured_llm = llm.with_structured_output(
    QueryEntities
)


def extract_entities(
    query: str
):

    from datetime import date
    today = date.today().strftime("%Y-%m-%d")

    prompt = f"""
Extract entities from the customer query.

Today's date is {today}. Use this to resolve all relative date expressions.

Query:
{query}

Return:

- model_number
- part_name
- city
- customer_name
- appointment_date
- appointment_time
- product_type

Rules:

- Convert appointment_date to YYYY-MM-DD format.
- "tomorrow" means {today} + 1 day, calculate the exact date.
- "next Monday", "next Friday", etc. means the upcoming weekday after today ({today}), calculate the exact date.
- Dates like "July 5th" refer to {today[:4]}-07-05 unless that date is already past, in which case use next year.
- Return appointment_time exactly as mentioned.
- If unavailable return null.
"""

    with warnings.catch_warnings():
        warnings.filterwarnings(
            "ignore",
            message=r"Pydantic serializer warnings:.*",
            category=UserWarning,
        )
        return structured_llm.invoke(
            prompt
        )