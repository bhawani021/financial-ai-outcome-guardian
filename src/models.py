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

