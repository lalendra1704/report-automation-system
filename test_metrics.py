from prometheus_client import generate_latest

from research_and_analyst.observability.metrics import (
    LLM_REQUESTS,
    LLM_LATENCY,
    LLM_TOKENS
)

LLM_REQUESTS.labels(status="success").inc()
LLM_LATENCY.observe(1.5)
LLM_TOKENS.labels(type="input").inc(100)
LLM_TOKENS.labels(type="output").inc(200)

print(generate_latest().decode())