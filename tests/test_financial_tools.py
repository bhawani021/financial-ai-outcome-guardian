import pytest
from pydantic import ValidationError

from src.models import AffordabilityInput
from src.financial_tools import calculate_affordability


def test_calculate_affordability():
    result = calculate_affordability(
        monthly_income=80000,
        monthly_expenses=45000,
        existing_emi=20000,
        proposed_emi=12000
    )

    assert result["total_emi"] == 32000
    assert result["remaining_monthly_income"] == 3000
    assert result["emi_to_income_percentage"] == 40


def test_negative_remaining_income():
    result = calculate_affordability(
        monthly_income=40000,
        monthly_expenses=30000,
        existing_emi=8000,
        proposed_emi=12000
    )

    assert result["remaining_monthly_income"] == -10000


def test_invalid_monthly_income():
    with pytest.raises(ValidationError):
        AffordabilityInput(
            monthly_income=0,
            monthly_expenses=45000,
            existing_emi=20000,
            proposed_emi=12000
        )


def test_invalid_proposed_emi():
    with pytest.raises(ValidationError):
        AffordabilityInput(
            monthly_income=80000,
            monthly_expenses=45000,
            existing_emi=20000,
            proposed_emi=-12000
        )