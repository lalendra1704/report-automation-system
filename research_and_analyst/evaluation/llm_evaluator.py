from deepeval.metrics import (
    AnswerRelevancyMetric,
    FaithfulnessMetric
)
from deepeval.test_case import LLMTestCase

from research_and_analyst.evaluation.groq_evaluator import (
    GroqEvaluator
)


def evaluate_answer(question, answer, context):

    test_case = LLMTestCase(
        input=question,
        actual_output=answer,
        retrieval_context=context
    )

    judge = GroqEvaluator()

    metrics = [
        AnswerRelevancyMetric(
            threshold=0.7,
            model=judge,
            async_mode=False
        ),
        FaithfulnessMetric(
            threshold=0.8,
            model=judge,
            async_mode=False
        )
    ]

    results = {}

    for metric in metrics:
        metric.measure(test_case)

        results[metric.__name__] = {
            "score": metric.score,
            "reason": metric.reason,
            "passed": metric.is_successful()
        }

    return results