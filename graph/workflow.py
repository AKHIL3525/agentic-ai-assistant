from langgraph.graph import (
    StateGraph,
    END
)

from graph.state import (
    SupportState
)

from graph.nodes import (
    conversation_node,
    entity_node,
    intent_node,
    supervisor_node,
    product_node,
    warranty_node,
    technology_node,
    inventory_node,
    scheduling_node,
    escalation_node,
    response_node
)


def route_after_supervisor(state):

    intent = state["intent"]

    if intent == "warranty_claim":
        return "product"

    elif intent == "spare_part_inquiry":
        return "inventory"

    elif intent == "installation_request":
        return "scheduling"

    elif intent == "technical_issue":
        return "escalation"

    elif intent == "general_information":
        return "technology"

    return "technology"


builder = StateGraph(
    SupportState
)


# Nodes
builder.add_node(
    "entity",
    entity_node
)

builder.add_node(
    "intent",
    intent_node
)

builder.add_node(
    "supervisor",
    supervisor_node
)

builder.add_node(
    "product",
    product_node
)

builder.add_node(
    "warranty",
    warranty_node
)

builder.add_node(
    "technology",
    technology_node
)

builder.add_node(
    "inventory",
    inventory_node
)

builder.add_node(
    "scheduling",
    scheduling_node
)

builder.add_node(
    "escalation",
    escalation_node
)

builder.add_node(
    "response",
    response_node
)

builder.add_node(
    "conversation",
    conversation_node
)


# Entry Point

builder.set_entry_point(
    "intent"
)


# Intent -> Supervisor

builder.add_edge(
    "intent",
    "entity"
)

builder.add_edge(
    "entity",
    "supervisor"
)

# Dynamic Routing

builder.add_conditional_edges(
    "supervisor",
    route_after_supervisor
)


# Warranty Flow

builder.add_edge(
    "product",
    "warranty"
)

builder.add_edge(
    "warranty",
    "response"
)


# Inventory Flow

builder.add_edge(
    "inventory",
    "response"
)


# Scheduling Flow

builder.add_edge(
    "scheduling",
    "response"
)


# Escalation Flow

builder.add_edge(
    "escalation",
    "response"
)


# Technology Flow

builder.add_edge(
    "technology",
    "response"
)


# Save Conversation

builder.add_edge(
    "response",
    "conversation"
)

builder.add_edge(
    "conversation",
    END
)


graph = builder.compile()