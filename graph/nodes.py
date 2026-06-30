from agents.product_agent import product_agent
from agents.warranty_agent import warranty_agent
from agents.technology_agent import technology_agent
from agents.response_agent import response_agent
from agents.intent_agent import (
    intent_agent
)
from agents.supervisor_agent import (
    supervisor_agent
)
from agents.inventory_agent import (
    inventory_agent
)

from agents.scheduling_agent import (
    scheduling_agent
)

from agents.escalation_agent import (
    escalation_agent
)
from services.conversation_service import (
    save_conversation
)
from agents.entity_extractor_agent import (
    extract_entities
)
from utils.date_parser import (
    normalize_date
)
from rag.config import (
    DEFAULT_CUSTOMER_NAME,
    DEFAULT_APPOINTMENT_TIME
)
def product_node(state):

    product = product_agent(
        state["query"]
    )

    state["product_data"] = (
        product.model_dump()
    )

    return state


def warranty_node(state):

    series = state["product_data"][
        "series"
    ]

    warranty = warranty_agent(
        series
    )

    state["warranty_data"] = (
        warranty
    )

    return state


def technology_node(state):

    technology = technology_agent(
        state["query"]
    )

    state["technology_data"] = (
        technology
    )

    return state


def response_node(state):

    if state.get("inventory_data"):
        state["final_response"] = state["inventory_data"]
        return state

    if state.get("scheduling_data"):
        state["final_response"] = state["scheduling_data"]
        return state

    if state.get("escalation_data"):
        state["final_response"] = state["escalation_data"]
        return state

    response = response_agent(
        state
    )

    state["final_response"] = response

    return state

def intent_node(state):

    result = intent_agent(
        state["query"]
    )

    state["intent"] = (
        result.intent
    )

    return state

def inventory_node(state):

    part_name = (
        state["entities"]
        .get("part_name")
    )

    if not part_name:

        state["inventory_data"] = (
            "No spare part specified."
        )

        return state

    result = inventory_agent(
        part_name
    )

    state["inventory_data"] = result

    return state

def scheduling_node(state):

    entities = state["entities"]

    customer_name = (
        entities.get("customer_name")
        or DEFAULT_CUSTOMER_NAME
    )

    city = entities.get("city")

    if not city:
        state["scheduling_data"] = (
            "Please specify your city to book an appointment."
        )
        return state

    appointment_date = (
        normalize_date(entities.get("appointment_date"))
        or "Next Available Date"
    )

    appointment_time = (
        entities.get("appointment_time")
        or DEFAULT_APPOINTMENT_TIME
    )

    result = scheduling_agent(
        customer_name=customer_name,
        city=city,
        appointment_date=appointment_date,
        appointment_time=appointment_time
    )

    state["scheduling_data"] = result

    return state

def escalation_node(state):

    entities = state.get("entities", {})

    customer_name = (
        entities.get("customer_name")
        or DEFAULT_CUSTOMER_NAME
    )

    result = escalation_agent(
        customer_name=customer_name,
        issue=state["query"]
    )

    state["escalation_data"] = result

    return state


def supervisor_node(state):

    state["next_agents"] = (
        supervisor_agent(
            state["intent"]
        )
    )

    return state

def conversation_node(state):
    save_conversation(
        session_id=state["session_id"],
        user_query=state["query"],
        ai_response=state["final_response"]
    )

    return state

def entity_node(state):

    entities = extract_entities(
        state["query"]
    )

    state["entities"] = (
        entities.model_dump()
    )

    return state