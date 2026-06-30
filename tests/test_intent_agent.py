from agents.intent_agent import (
    intent_agent
)

queries = [
    "What warranty does AH-X18PEV have?",
    "Explain Plasmacluster technology",
    "My AC is not cooling",
    "Need installation for my new AC",
    "Is the fan motor available?"
]

for q in queries:

    result = intent_agent(q)

    print(q)

    print(result.intent)

    print("-" * 50)