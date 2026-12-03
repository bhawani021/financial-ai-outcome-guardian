from src.retrieval import (
    sparse_retrieval,
    hybrid_retrieval
)

from src.retrieval_evaluation import hit_rate


def test_sparse_retrieval():
    documents = [
        "loan affordability",
        "emergency savings",
        "customer protection"
    ]

    results = sparse_retrieval(
        "affordability",
        documents,
        top_k=1
    )

    assert results == ["loan affordability"]


def test_hybrid_retrieval():
    dense = ["policy A", "policy B"]
    sparse = ["policy B", "policy C"]

    results = hybrid_retrieval(dense, sparse)

    assert results[0] == "policy B"


def test_hit_rate():
    results = [
        {"found": True},
        {"found": True},
        {"found": False}
    ]

    assert hit_rate(results) == 2 / 3