from src.financial_tools import assess_financial_risk


def test_baseline_financial_risk():
    result = assess_financial_risk(
        80000, 45000, 20000, 12000, 50000
    )

    assert result["baseline"]["total_emi"] == 32000
    assert result["baseline"]["remaining_monthly_income"] == 3000
    assert result["baseline"]["emi_to_income_percentage"] == 40
    assert result["risk_level"] == "HIGH"


def test_financial_scenarios():
    result = assess_financial_risk(
        80000, 45000, 20000, 12000, 50000
    )

    assert result["scenarios"] == {
        "income_reduction": -5000,
        "expense_increase": -1500,
        "unexpected_expense": -12000,
        "income_increase": 11000
    }


def test_emergency_coverage():
    result = assess_financial_risk(
        80000, 45000, 20000, 12000, 50000
    )

    assert result["emergency_coverage_months"] == 0.65


def test_low_risk_customer():
    result = assess_financial_risk(
        150000, 40000, 10000, 12000, 500000
    )

    assert result["risk_level"] == "LOW"


def test_critical_risk_customer():
    result = assess_financial_risk(
        40000, 30000, 8000, 12000, 10000
    )

    assert result["risk_level"] == "CRITICAL"


def test_zero_monthly_commitments():
    result = assess_financial_risk(
        80000, 0, 0, 0, 50000
    )

    assert result["emergency_coverage_months"] is None
