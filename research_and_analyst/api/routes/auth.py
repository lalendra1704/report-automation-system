from fastapi import Request

from slowapi.util import get_remote_address

from research_and_analyst.api.rate_limiter import limiter

from fastapi import APIRouter, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from research_and_analyst.database.models import User
from research_and_analyst.api.dependencies import Database

from research_and_analyst.api.models.request_models import (
    UserRequest
)

from research_and_analyst.api.security import (
    hash_password,
    verify_password,
    create_access_token
)

router = APIRouter(prefix="/api/v1/auth")


@router.post("/register", status_code=201)
@limiter.limit("5/minute", key_func=get_remote_address)
def register(request: Request, body: UserRequest, db: Database):

    user = User(
        username=body.username,
        hashed_password=hash_password(body.password)
    )

    db.add(user)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Username already exists")

    return {"message": "Registration successful"}


@router.post("/login")
@limiter.limit("5/minute", key_func=get_remote_address)
def login(request: Request, body: UserRequest, db: Database):

    user = db.scalar(
        select(User).where(
            User.username == body.username
        )
    )

    if not user or not verify_password(
        body.password,
        user.hashed_password
    ):
        raise HTTPException(401, "Invalid credentials")

    token = create_access_token(user.id)

    return {
        "access_token": token,
        "token_type": "bearer"
    }