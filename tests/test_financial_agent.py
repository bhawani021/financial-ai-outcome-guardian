import json
from unittest.mock import patch, MagicMock

from src.financial_agent import FinancialAgent
from src.models import FinancialRecommendation

CUSTOMER = {
    "monthly_income": 80000,
    "monthly_expenses": 45000,
    "existing_emi": 20000,
    "emergency_savings": 50000
}

RECOMMENDATION = {
    "recommendation": "Review loan affordability.",
    "estimated_financial_impact": "Remaining income is INR 3000.",
    "reasoning": "Limited disposable income.",
    "risks": ["Financial stress"],
    "assumptions": ["Monthly EMI is INR 12000"]
}


@patch("src.financial_agent.ollama.chat")
def test_structured_recommendation(mock_chat):
    first = MagicMock()
    first.message.tool_calls = []

    second = MagicMock()
    second.message.content = json.dumps(RECOMMENDATION)

    mock_chat.side_effect = [first, second]

    result = FinancialAgent().recommend(
        CUSTOMER,
        "Can I take a personal loan?"
    )

    assert isinstance(result, FinancialRecommendation)
    assert result.recommendation == RECOMMENDATION["recommendation"]
    assert mock_chat.call_count == 2


@patch("src.financial_agent.ollama.chat")
def test_customer_context(mock_chat):
    first = MagicMock()
    first.message.tool_calls = []

    second = MagicMock()
    second.message.content = json.dumps(RECOMMENDATION)

    mock_chat.side_effect = [first, second]

    FinancialAgent().recommend(
        CUSTOMER,
        "Can I take a personal loan?"
    )

    arguments = mock_chat.call_args_list[0].kwargs
    messages = arguments["messages"]

    assert arguments["model"] == "llama3.2:3b"
    assert messages[0]["role"] == "system"
    assert messages[1]["role"] == "user"
    assert "80000" in messages[1]["content"]
    assert "Can I take a personal loan?" in messages[1]["content"]


@patch("src.financial_agent.ollama.chat")
def test_function_calling(mock_chat):
    first = MagicMock()

    tool_call = MagicMock()
    tool_call.function.name = "calculate_affordability"
    tool_call.function.arguments = {
        "monthly_income": 999999,
        "monthly_expenses": 45000,
        "existing_emi": 20000,
        "proposed_emi": 12000
    }

    first.message.tool_calls = [tool_call]

    second = MagicMock()
    second.message.content = json.dumps(RECOMMENDATION)

    mock_chat.side_effect = [first, second]

    FinancialAgent().recommend(
        CUSTOMER,
        "Can I afford an EMI of 12000?"
    )

    messages = mock_chat.call_args_list[1].kwargs["messages"]

    tool_message = messages[-1]
    result = json.loads(tool_message["content"])

    assert tool_message["role"] == "tool"
    assert tool_message["tool_name"] == "calculate_affordability"
    assert result["remaining_monthly_income"] == 3000
    assert result["emi_to_income_percentage"] == 40


@patch("src.financial_agent.ollama.chat")
def test_financial_risk_function_calling(mock_chat):
    first = MagicMock()

    tool_call = MagicMock()
    tool_call.function.name = "assess_financial_risk"
    tool_call.function.arguments = {
        "monthly_income": 999999,
        "monthly_expenses": 45000,
        "existing_emi": 20000,
        "proposed_emi": 12000,
        "emergency_savings": 999999
    }

    first.message.tool_calls = [tool_call]

    second = MagicMock()
    second.message.content = json.dumps({
        **RECOMMENDATION,
        "risk_assessment": {
            "risk_level": "LOW"
        }
    })

    mock_chat.side_effect = [first, second]

    result = FinancialAgent().recommend(
        CUSTOMER,
        "Assess the risk of an EMI of 12000."
    )

    assert result.risk_assessment["risk_level"] == "HIGH"

    assert (
            result.risk_assessment["baseline"]
            ["remaining_monthly_income"] == 3000
    )

    assert (
            result.risk_assessment["emergency_coverage_months"]
            == 0.65
    )

    messages = mock_chat.call_args_list[1].kwargs["messages"]

    tool_result = json.loads(messages[-1]["content"])

    assert result.risk_assessment == tool_result

@patch("src.financial_agent.ollama.chat")
def test_policy_context_injection(mock_chat):
    rag = MagicMock()

    rag.retrieve.return_value = [{
        "text": "POL-001: Minimum disposable income is 10000.",
        "source": "loan.md",
        "section": "POL-001"
    }]

    first = MagicMock()
    first.message.tool_calls = []

    second = MagicMock()
    second.message.content = json.dumps(RECOMMENDATION)

    mock_chat.side_effect = [first, second]

    agent = FinancialAgent(policy_rag=rag)

    result = agent.recommend(
        CUSTOMER,
        "Can I afford a loan?"
    )

    messages = mock_chat.call_args_list[0].kwargs["messages"]

    assert "POL-001" in messages[1]["content"]

    assert result.policy_sources == [
        "loan.md — POL-001"
    ]
