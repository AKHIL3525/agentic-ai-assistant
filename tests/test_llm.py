from rag.llm import get_llm

llm = get_llm()

response = llm.invoke(
    "Say hello and tell me you are working."
)

print(response.content)