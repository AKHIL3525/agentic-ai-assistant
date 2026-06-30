from graph.workflow import graph


result = graph.invoke(
    {
        "query":
        "Tell me about AH-X18PEV, its warranty and technology."
    }
)

print(
    result["final_response"]
)