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