import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

import time

from research_and_analyst.logger.logging_config import get_logger

from research_and_analyst.observability.metrics import (
    LLM_REQUESTS,
    LLM_LATENCY,
    LLM_TOKENS
)
from groq import RateLimitError, BadRequestError

logger = get_logger(__name__)

load_dotenv()


def get_llm(max_tokens=2000):
    return ChatGroq(
        api_key=os.getenv("GROQ_API_KEY"),
        model="openai/gpt-oss-20b",
        temperature=0,
        max_tokens=max_tokens
    )

from groq import RateLimitError
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception
)

def is_retryable_error(error):
    return (
        isinstance(error, RateLimitError)
        or (
            isinstance(error, BadRequestError)
            and getattr(error, "code", None)
            == "json_validate_failed"
        )
    )

@retry(
    retry=retry_if_exception(is_retryable_error),
    stop=stop_after_attempt(3),
    wait=wait_exponential(
        multiplier=2,
        min=2,
        max=60
    ),
    reraise=True
)

def invoke_with_retry(llm, prompt):

    start_time = time.perf_counter()

    try:
        response = llm.invoke(prompt)

        latency = time.perf_counter() - start_time

        usage = getattr(response, "usage_metadata", None) or {}

        LLM_REQUESTS.labels(status="success").inc()

        LLM_LATENCY.observe(latency)

        LLM_TOKENS.labels(type="input").inc(
            usage.get("input_tokens") or 0
        )

        LLM_TOKENS.labels(type="output").inc(
            usage.get("output_tokens") or 0
        )

        logger.info(
            f"Model={getattr(llm, 'model_name', 'structured_llm')} | "
            f"Latency={latency:.2f}s | "
            f"Input Tokens={usage.get('input_tokens')} | "
            f"Output Tokens={usage.get('output_tokens')} | "
            f"Total Tokens={usage.get('total_tokens')}"
        )

        return response

    except Exception as e:

        latency = time.perf_counter() - start_time
        LLM_REQUESTS.labels(status="failed").inc()

        LLM_LATENCY.observe(latency)

        logger.warning(
            f"LLM failed | "
            f"Latency={latency:.2f}s | "
            f"Error={type(e).__name__}"
        )

        raise