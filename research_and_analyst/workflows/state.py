from typing import TypedDict, Annotated
import operator

class Analyst(TypedDict):
    name: str
    role: str
    focus: str


class ResearchState(TypedDict):
    topic: str
    
    plan: str

    analysts: list[Analyst]

    analyst_results: Annotated[list[str], operator.add]

    approved: bool

    final_report: str

    research_gaps: list[str]
    
    research_sufficient: bool
    
    iteration: int

    evidence_sources: Annotated[list[dict], operator.add]

    verified_claims: list[dict]

    rejected_claims: list[dict]

    evaluation: dict
    quality_score: float
    revision_count: int
    revision_feedback: list[str]
    quality_passed: bool


class AnalystState(TypedDict):
    topic: str
    analyst: Analyst
    research_gaps: list[str]