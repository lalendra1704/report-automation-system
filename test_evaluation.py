import json

from research_and_analyst.evaluation.llm_evaluator import (
    evaluate_answer
)

result = evaluate_answer(
    question="What is RAG?",
    answer="RAG combines retrieval with LLM generation.",
    context=[
        "RAG retrieves relevant information from "
        "external sources and uses it to generate answers."
    ]
)

print(json.dumps(result, indent=2))