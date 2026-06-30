import warnings
import uuid
warnings.filterwarnings("ignore", category=UserWarning, module="pydantic")


from pathlib import Path
from pprint import pprint

from graph.workflow import graph


print("=" * 80)
print("GRAPH INFORMATION")
print("=" * 80)

print("\nCompiled Graph:")
print(graph)

print("\nGraph Type:")
print(type(graph))

print("\nNodes:")
try:
    pprint(graph.nodes)
except Exception:
    print("Unable to print nodes.")


print("\n" + "=" * 80)
print("GRAPH VISUALIZATION")
print("=" * 80)

try:

    png = graph.get_graph().draw_mermaid_png()

    Path("graph.png").write_bytes(png)

    print("Graph saved as graph.png")

except Exception as e:

    print("PNG generation failed.")
    print(e)


try:

    mermaid = graph.get_graph().draw_mermaid()

    print("\nMermaid Diagram:\n")
    print(mermaid)

except Exception as e:

    print("Mermaid generation failed.")
    print(e)


print("\n" + "=" * 80)
print("TEST EXECUTION")
print("=" * 80)

queries = [

    "What warranty does AH-X18PEV have?",

    "Is Fan Motor available in Mumbai?",

    "Need AC installation tomorrow in Chennai",

    "My AC is not cooling",

    "Explain Plasmacluster technology"

]

for query in queries:

    print("\n" + "-" * 80)

    print("QUERY:")
    print(query)

    result = graph.invoke(
        {
            "query": query
        }
    )

    print("\nFINAL STATE:")

    pprint(result)

    print("\nFINAL RESPONSE:")

    print(result["final_response"])