from typing import Annotated
from fastapi import Request
import jwt

from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from research_and_analyst.database.db import SessionLocal
from research_and_analyst.database.models import User
from research_and_analyst.api.security import decode_access_token


bearer_scheme = HTTPBearer(auto_error=False)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


Database = Annotated[Session, Depends(get_db)]


def get_current_user(
    db: Database,
    request: Request,
    credentials: Annotated[
        HTTPAuthorizationCredentials | None,
        Depends(bearer_scheme)
    ]
):
    error = HTTPException(
        status_code=401,
        detail="Invalid or expired token",
        headers={"WWW-Authenticate": "Bearer"}
    )

    if credentials is None:
        raise error

    try:
        payload = decode_access_token(credentials.credentials)
        user_id = payload["sub"]

    except jwt.InvalidTokenError:
        raise error

    user = db.get(User, user_id)

    if user is None:
        raise error

    request.state.user_id = user.id
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]