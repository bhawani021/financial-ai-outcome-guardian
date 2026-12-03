from time import perf_counter


def evaluate_retrieval(rag, test_cases, top_k=3):
    results = []

    for case in test_cases:
        start = perf_counter()

        policies = rag.retrieve(
            case["query"],
            top_k
        )

        latency = perf_counter() - start

        retrieved_text = "\n".join(
            policy["text"] for policy in policies
        )

        found = case["expected_policy"] in retrieved_text

        results.append({
            "query": case["query"],
            "expected_policy": case["expected_policy"],
            "found": found,
            "latency_ms": round(latency * 1000, 2)
        })

    return results


def hit_rate(results):
    if not results:
        return 0

    hits = 0

    for result in results:
        if result["found"]:
            hits += 1

    return hits / len(results)