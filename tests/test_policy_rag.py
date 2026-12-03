from unittest.mock import patch

import numpy as np
import pytest

from src.policy_rag import PolicyRAG


@pytest.fixture
def rag(tmp_path):
    policy = tmp_path / "loan.md"

    policy.write_text(
        "# Loan Policy\n\n"
        "## POL-001\n\n"
        "Minimum disposable income is INR 10000."
    )

    with patch("src.policy_rag.SentenceTransformer") as model:
        model.return_value.encode.return_value = np.array(
            [1.0, 0.0, 0.0]
        )

        rag = PolicyRAG()
        rag.collection.delete(
            ids=rag.collection.get()["ids"]
        ) if rag.collection.count() else None

        rag.ingest(tmp_path)

        yield rag


def test_policy_ingestion(rag):
    assert rag.collection.count() > 0


def test_policy_retrieval(rag):
    results = rag.retrieve("Minimum income")

    assert len(results) > 0
    assert results[0]["source"] == "loan.md"


def test_metadata_filtering(rag):
    results = rag.retrieve(
        "Minimum income",
        category="loan"
    )

    assert len(results) > 0


def test_invalid_category(rag):
    results = rag.retrieve(
        "Minimum income",
        category="unknown"
    )

    assert results == []