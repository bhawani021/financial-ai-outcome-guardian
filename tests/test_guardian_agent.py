from unittest.mock import Mock

from src.guardian_agent import GuardianAgent
from src.models import GuardianAction


def create_guardian():
    return GuardianAgent(policy_rag=Mock())


def test_approve_low_risk():
    guardian = create_guardian()

    decision, _ = guardian.evaluate(
        {
            "risk_level": "LOW",
            "emergency_coverage_months": 6
        },
        [{"text": "Financial policy"}]
    )

    assert decision == "APPROVE"


def test_high_risk_requires_review():
    guardian = create_guardian()

    decision, _ = guardian.evaluate(
        {"risk_level": "HIGH"},
        [{"text": "Financial policy"}]
    )

    assert decision == "HUMAN_REVIEW"


def test_critical_risk_is_blocked():
    guardian = create_guardian()

    decision, _ = guardian.evaluate(
        {"risk_level": "CRITICAL"},
        []
    )

    assert decision == "BLOCK"


def test_missing_evidence_requires_review():
    guardian = create_guardian()

    decision, _ = guardian.evaluate(None, [])

    assert decision == "HUMAN_REVIEW"


def test_insufficient_emergency_savings():
    guardian = create_guardian()

    decision, _ = guardian.evaluate(
        {
            "risk_level": "LOW",
            "emergency_coverage_months": 1
        },
        [{"text": "Financial policy"}]
    )

    assert decision == "HUMAN_REVIEW"


def test_react_execution_loop():
    guardian = create_guardian()

    guardian.select_action = Mock(side_effect=[
        GuardianAction(
            action="assess_financial_risk",
            reason="Assess affordability"
        ),
        GuardianAction(
            action="retrieve_policies",
            reason="Retrieve relevant policies",
            query="Loan affordability"
        ),
        GuardianAction(
            action="finish",
            reason="Evidence collected"
        )
    ])

    guardian.execute_tool = Mock(side_effect=[
        {
            "risk_level": "LOW",
            "emergency_coverage_months": 6
        },
        [{
            "source": "loan_affordability.md",
            "section": "POL-001",
            "text": "Minimum disposable income"
        }]
    ])

    recommendation = Mock()
    recommendation.model_dump.return_value = {}

    result = guardian.verify(
        customer={},
        request="Personal loan",
        recommendation=recommendation,
        proposed_emi=12000
    )

    assert result.decision == "APPROVE"
    assert result.iterations == 3
    assert guardian.execute_tool.call_count == 2


def test_maximum_iterations():
    guardian = create_guardian()

    guardian.select_action = Mock(
        return_value=GuardianAction(
            action="finish",
            reason="Attempt to finish"
        )
    )

    recommendation = Mock()
    recommendation.model_dump.return_value = {}

    result = guardian.verify(
        customer={},
        request="Personal loan",
        recommendation=recommendation,
        proposed_emi=12000
    )

    assert result.decision == "HUMAN_REVIEW"
    assert result.iterations == 5
