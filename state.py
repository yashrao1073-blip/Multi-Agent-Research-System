from typing import TypedDict


class ResearchState(TypedDict, total=False):
    question: str
    sources: list[dict]
    findings: str
    analysis: str
    verification: str
    approved: bool
    attempts: int
    report: str
