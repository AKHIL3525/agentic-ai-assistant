from agents.escalation_agent import (
    escalation_agent
)

response = escalation_agent(
    customer_name="Akhil",
    issue="AC not cooling after compressor replacement"
)

print(response)