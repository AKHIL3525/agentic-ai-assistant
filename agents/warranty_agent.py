from rag.llm import get_llm
from tools.policy_tool import policy_tool

llm = get_llm()


def warranty_agent(series_name: str):

    context = policy_tool(
        f"What is the warranty for {series_name}"
    )

    prompt = f"""
You are a Sharp India Warranty Specialist.

Use ONLY the information below.

Context:
{context}

Series:
{series_name}

Provide:
1. Compressor Warranty
2. PCB Warranty
3. Product Warranty
4. Warranty Conditions

Answer professionally.
"""

    response = llm.invoke(prompt)

    return response.content