from unittest.mock import Mock
from langchain_core.messages import AIMessage

from research_and_analyst.config.llm import (
    invoke_with_retry
)


def test_llm_response():
    llm = Mock()
    llm.model_name = "mock-model"

    llm.invoke.return_value = AIMessage(
        content="Agentic AI uses autonomous agents.",
        usage_metadata={
            "input_tokens": 10,
            "output_tokens": 20,
            "total_tokens": 30
        }
    )

    response = invoke_with_retry(
        llm, "Explain Agentic AI"
    )

    assert response.content == (
        "Agentic AI uses autonomous agents."
    )

    assert response.usage_metadata["total_tokens"] == 30

    llm.invoke.assert_called_once_with(
        "Explain Agentic AI"
    )