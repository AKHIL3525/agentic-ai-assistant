from typing import NotRequired, TypedDict


class SupportState(TypedDict):

    query: str

    session_id: str

    intent: NotRequired[str]

    entities: NotRequired[dict]

    next_agents: NotRequired[list]

    product_data: NotRequired[dict]

    warranty_data: NotRequired[str]

    technology_data: NotRequired[str]

    inventory_data: NotRequired[str]

    scheduling_data: NotRequired[str]

    escalation_data: NotRequired[str]

    final_response: NotRequired[str]