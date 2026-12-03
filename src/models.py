from typing import Literal
from pydantic import BaseModel, Field

class AffordabilityInput(BaseModel):
    monthly_income: float = Field(gt=0)
    monthly_expenses: float = Field(gt=0)
    existing_emi: float = Field(gt=0)
    proposed_emi: float = Field(ge=0)

class FinancialRiskInput(AffordabilityInput):
    emergency_saving: float = Field(ge=0)

class FinancialRecommendation(BaseModel):
    recommendation: str
    estimated_financial_impact: str
    reasoning: str
    risks: list[str]
    assumptions: list[str]
    risk_assessment: dict | None = None
    policy_sources: list[str] = Field(default_factory=list)

class GuardianAction(BaseModel):

    action: Literal[
        "assess_financial_risk",
        "retrieve_policies",
        "finish"
    ]

    reason: str
    query: str = ""

class GuardianDecision(BaseModel):
    decision: Literal["APPROVE", "HUMAN_REVIEW", "BLOCK"]
    reasoning: str
    risk_assessment: dict | None = None
    policy_sources: list[str] = Field(default_factory=list)
    iterations: int
    execution_trace: list[dict] = Field(default_factory=list)




