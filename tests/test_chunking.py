from src.chunking import (
    fixed_size_chunking,
    sliding_window_chunking,
    recursive_chunking,
    structure_based_chunking
)


def test_fixed_size_chunking():
    assert fixed_size_chunking("abcdefgh", 4) == [
        "abcd", "efgh"
    ]


def test_sliding_window_chunking():
    assert sliding_window_chunking(
        "abcdefgh", 4, 2
    ) == ["abcd", "cdef", "efgh", "gh"]


def test_recursive_chunking():
    chunks = recursive_chunking("Financial policy")

    assert chunks == ["Financial policy"]


def test_structure_based_chunking():
    text = """
    # Policy
    ## Income
    Minimum income requirement.
    
    ## Expenses
    Maximum expense requirement.
    """

    chunks = structure_based_chunking(text)

    assert len(chunks) >= 2
    assert any("Minimum income" in chunk for chunk in chunks)
    assert any("Maximum expense" in chunk for chunk in chunks)