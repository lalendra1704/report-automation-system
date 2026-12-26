from research_and_analyst.config.llm import (
    get_llm,
    invoke_with_retry
)

llm = get_llm()

response = invoke_with_retry(
    llm,
    "Explain RAG in one sentence."
)

print(response.content)