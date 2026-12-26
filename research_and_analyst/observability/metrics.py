from prometheus_client import Counter, Histogram

LLM_REQUESTS = Counter(
    "llm_requests_total",
    "Total LLM call attempts",
    ["status"]
)

LLM_LATENCY = Histogram(
    "llm_latency_seconds",
    "LLM call latency"
)

LLM_TOKENS = Counter(
    "llm_tokens_total",
    "Total LLM tokens consumed",
    ["type"]
)