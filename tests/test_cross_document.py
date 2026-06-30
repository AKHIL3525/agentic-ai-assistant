from agents.product_agent import product_agent
from agents.warranty_agent import warranty_agent

query = "What warranty does AH-X18PEV have?"

product = product_agent(query)

print("MODEL:", product.model)
print("SERIES:", product.series)

warranty = warranty_agent(
    product.series
)

print("\n")
print(warranty)