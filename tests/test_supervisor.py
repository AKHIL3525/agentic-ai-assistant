# tests/test_supervisor.py

from agents.intent_agent import (
    intent_agent
)

from agents.supervisor_agent import (
    supervisor_agent
)

query = (
    "What warranty does AH-X18PEV have?"
)

intent = intent_agent(
    query
)

route = supervisor_agent(
    intent.intent
)

print(intent.intent)

print(route)