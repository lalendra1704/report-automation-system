import os
import re

from guardrails import Guard
from guardrails.validator_base import (
    Validator,
    register_validator,
    PassResult,
    FailResult
)

import os

os.environ["OTEL_SDK_DISABLED"] = "true"


@register_validator(
    name="secret-leakage",
    data_type="string"
)
class SecretLeakage(Validator):

    def _validate(self, value, metadata):

        pattern = r"gsk_[A-Za-z0-9]{20,}"

        secrets = [
            os.getenv("GROQ_API_KEY"),
            os.getenv("TAVILY_API_KEY"),
            os.getenv("JWT_SECRET_KEY")
        ]

        if re.search(pattern, value) or any(
            secret and secret in value
            for secret in secrets
        ):
            return FailResult(
                error_message="Sensitive information detected"
            )

        return PassResult()


guard = Guard().use(
    SecretLeakage(on_fail="exception")
)


def validate_output(text: str) -> str:

    result = guard.validate(text)

    if not result.validation_passed:
        raise ValueError("Output validation failed")

    return result.validated_output