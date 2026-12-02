def calculate_affordability(
        monthly_income: float,
        monthly_expenses: float,
        existing_emi: float,
        proposed_emi: float
) -> dict:
    total_emi = existing_emi + proposed_emi

    remaining_income = monthly_income - monthly_expenses - total_emi

    return {
        "total_emi": round(total_emi, 2),
        "remaining_monthly_income": round(remaining_income, 2),
        "emi_to_income_percentage": round(
            total_emi / monthly_income * 100, 2
        )
    }


def simulate_financial_scenarios(
        monthly_income,
        monthly_expenses,
        existing_emi,
        proposed_emi
):
    scenarios = {
        "income_reduction": (
            monthly_income * 0.9,
            monthly_expenses
        ),
        "expense_increase": (
            monthly_income,
            monthly_expenses * 1.1
        ),
        "unexpected_expense": (
            monthly_income,
            monthly_expenses + 15000
        ),
        "income_increase": (
            monthly_income * 1.1,
            monthly_expenses
        )
    }

    return {
        name: calculate_affordability(
            income,
            expenses,
            existing_emi,
            proposed_emi
        )["remaining_monthly_income"]
        for name, (income, expenses) in scenarios.items()
    }

def classify_risk(baseline: calculate_affordability, scenarios: dict):

    remaining = baseline["remaining_monthly_income"]
    emi_ratio = baseline["emi_to_income_percentage"]

    if remaining < 0:
        return "CRITICAL"

    if (remaining < 10000
            or emi_ratio > 50
            or scenarios["income_reduction"] < 0
    ):
        return "HIGH"

    return "LOW"

def assess_financial_risk(
        monthly_income: float,
        monthly_expenses: float,
        existing_emi: float,
        proposed_emi: float,
        emergency_saving: float
) -> dict:

    baseline = calculate_affordability(
        monthly_income,
        monthly_expenses,
        existing_emi,
        proposed_emi
    )

    scenarios = simulate_financial_scenarios(
        monthly_income,
        monthly_expenses,
        existing_emi,
        proposed_emi
    )

    monthly_commitments = (
        monthly_expenses + baseline["total_emi"]
    )

    emergency_coverage = (
        round(emergency_saving / monthly_commitments, 2)
        if monthly_commitments > 0
        else None
    )

    return {
        "baseline": baseline,
        "emergency_coverage_months": emergency_coverage,
        "scenarios": scenarios,
        "risk_level": classify_risk(baseline, scenarios)
    }


