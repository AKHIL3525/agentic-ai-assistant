from agents.product_agent import product_agent
from agents.technology_agent import technology_agent

query = (
    "Tell me about AH-X18PEV and explain its technology."
)

product = product_agent(query)

print("MODEL:", product.model)
print("SERIES:", product.series)

tech_response = technology_agent(
    "Explain Plasmacluster Ion technology"
)

print("\n")
print(tech_response)