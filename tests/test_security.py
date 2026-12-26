import jwt
import pytest

from research_and_analyst.api.security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token
)


def test_password_hashing():
    password = "TestPassword123"
    hashed = hash_password(password)

    assert hashed != password


def test_correct_password():
    hashed = hash_password("TestPassword123")

    assert verify_password("TestPassword123", hashed)


def test_wrong_password():
    hashed = hash_password("TestPassword123")

    assert not verify_password("WrongPassword", hashed)


def test_valid_jwt():
    token = create_access_token("user123")
    payload = decode_access_token(token)

    assert payload["sub"] == "user123"


def test_invalid_jwt():
    with pytest.raises(jwt.InvalidTokenError):
        decode_access_token("invalid-token")