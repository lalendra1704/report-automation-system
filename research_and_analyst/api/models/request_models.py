from typing import Literal

from pydantic import BaseModel, Field

#इस class को Pydantic model बनाओ और incoming data validate करो।

class ResearchRequest(BaseModel):
    topic: str = Field(min_length=3, max_length=500)
    mode: Literal["quick", "standard", "deep"] = "standard"
    instructions: str = ""

class ApprovalRequest(BaseModel):

    approved: bool

class UserRequest(BaseModel):
    username: str = Field(min_length=3, max_length=100)
    password: str = Field(min_length=8, max_length=128)

