from agents.product_agent import product_agent
from agents.warranty_agent import warranty_agent
from agents.technology_agent import technology_agent
from agents.response_agent import response_agent


query = (
    "Tell me about AH-X18PEV, its warranty and technology."
)

product = product_agent(query)

warranty = warranty_agent(
    product.series
)

technology = technology_agent(
    "Explain Plasmacluster Ion technology"
)

final_response = response_agent(
    query,
    product.model_dump(),
    warranty,
    technology
)

print(final_response)