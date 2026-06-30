from rag.llm import get_llm

llm = get_llm()


def response_agent(state):

    prompt = f"""
You are a Sharp India Customer Support Specialist.

Customer Question:
{state.get("query", "")}

Intent:
{state.get("intent", "")}

Product Information:
{state.get("product_data", "")}

Warranty Information:
{state.get("warranty_data", "")}

Technology Information:
{state.get("technology_data", "")}

Inventory Information:
{state.get("inventory_data", "")}

Scheduling Information:
{state.get("scheduling_data", "")}

Escalation Information:
{state.get("escalation_data", "")}

Generate the final customer response.

Rules:
- Use only the information provided.
- If inventory information exists, include stock and warehouse details.
- If scheduling information exists, include appointment details.
- If escalation information exists, include ticket details.
- If warranty information exists, include warranty details.
- If technology information exists, explain the technology.
- Do not mention internal agents.
- Do not mention retrieved context.
- Be professional and concise.
"""

    response = llm.invoke(prompt)

    return response.content