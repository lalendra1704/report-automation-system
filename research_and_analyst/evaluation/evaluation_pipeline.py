import json
from pathlib import Path

from research_and_analyst.config.llm import get_llm
from research_and_analyst.evaluation.dataset_loader import load_dataset
from research_and_analyst.evaluation.llm_evaluator import evaluate_answer


def run_evaluation():

    dataset = load_dataset()
    llm = get_llm()
    results = []

    for item in dataset:

        print("Evaluating:", item["question"])

        prompt = f"""
        Context: {item["context"]}
        Question: {item["question"]}
        Answer using the given context.
        """

        answer = llm.invoke(prompt).content

        scores = evaluate_answer(
            question=item["question"],
            answer=answer,
            context=item["context"]
        )

        results.append({
            "id": item["id"],
            "question": item["question"],
            "expected_output": item["expected_output"],
            "actual_output": answer,
            "evaluation": scores
        })

    Path("evaluation_reports").mkdir(exist_ok=True)

    with open(
        "evaluation_reports/results.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(results, file, indent=2)

    print("Evaluation report generated.")