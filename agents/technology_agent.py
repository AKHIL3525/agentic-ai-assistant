from rag.llm import get_llm
from tools.technology_tool import technology_tool

llm = get_llm()


def technology_agent(query: str):

    context = technology_tool(query)

    prompt = f"""
You are a Sharp India Technology Specialist.

Use ONLY the information provided below.

Context:
{context}

Question:
{query}

Explain:
1. Technology Name
2. Purpose
3. Benefits
4. Any performance advantages
5. Any awards or recognition mentioned

Provide a professional customer-friendly response.
"""

    response = llm.invoke(prompt)

    return response.content