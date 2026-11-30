from unittest.mock import patch
from src.financial_agent import FinancialAgent


@patch("src.financial_agent.ollama.chat")
def test_generate_recommendation(mock_chat):
    mock_chat.return_value.message.content = (
        "Review loan affordability before applying."
    )

    agent = FinancialAgent()

    result = agent.recommend(
        {"monthly_income": 80000},
        "Can I take a personal loan?"
    )

    assert result == (
        "Review loan affordability before applying."
    )

    mock_chat.assert_called_once()


@patch("src.financial_agent.ollama.chat")
def test_customer_context(mock_chat):
    agent = FinancialAgent()

    agent.recommend(
        {"monthly_income": 80000},
        "Can I take a personal loan?"
    )

    arguments = mock_chat.call_args.kwargs
    messages = arguments["messages"]

    assert arguments["model"] == "llama3.2:3b"
    assert messages[0]["role"] == "system"
    assert messages[1]["role"] == "user"
    assert "80000" in messages[1]["content"]
    assert "Can I take a personal loan?" in messages[1]["content"]