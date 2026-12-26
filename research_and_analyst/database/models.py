from uuid import uuid4

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Boolean
from sqlalchemy import ForeignKey


from research_and_analyst.database.db import Base


class ResearchRun(Base):
    __tablename__ = "research_runs"

    user_id: Mapped[str | None] = mapped_column(
    String,
    ForeignKey("users.id"),
    nullable=True,
    index=True
)

    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
        default=lambda: str(uuid4())
    )

    topic: Mapped[str] = mapped_column(String(500))

    mode: Mapped[str] = mapped_column(
        String(20),
        default="standard"
    )

    instructions: Mapped[str] = mapped_column(
        String,
        default=""
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="pending"
    )

class ResearchJob(Base):
    __tablename__ = "research_jobs"

    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
        default=lambda: str(uuid4())
    )

    run_id: Mapped[str] = mapped_column(String)

    action: Mapped[str] = mapped_column(
        String(20),
        default="start"
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="pending"
    )

    # Inside ResearchJob class
    approved: Mapped[bool | None] = mapped_column(
        Boolean,
        nullable=True
)

class User(Base):

    __tablename__ = "users"

    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
        default=lambda: str(uuid4())
    )

    username: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    hashed_password: Mapped[str] = mapped_column(
        String,
        nullable=False
    )


