from rank_bm25 import BM25Okapi


def tokenize(text):
    return text.lower().split()


def sparse_retrieval(query, documents, top_k=3):
    if not documents:
        return []

    tokenized_documents = [
        tokenize(document) for document in documents
    ]

    bm25 = BM25Okapi(tokenized_documents)

    return bm25.get_top_n(
        tokenize(query),
        documents,
        n=top_k
    )


def hybrid_retrieval(dense_results, sparse_results, top_k=3):
    scores = {}

    for results in [dense_results, sparse_results]:

        for rank, document in enumerate(results, start=1):

            if document not in scores:
                scores[document] = 0

            scores[document] += 1 / (60 + rank)

    ranked_documents = sorted(
        scores,
        key=scores.get,
        reverse=True
    )

    return ranked_documents[:top_k]


def multi_query_retrieval(rag, queries, top_k=3):
    documents = {}

    for query in queries:
        results = rag.retrieve(query, top_k)

        for result in results:
            documents[result["text"]] = result

    return list(documents.values())


def rerank(query, documents, reranker, top_k=3):
    if not documents:
        return []

    pairs = []

    for document in documents:
        pairs.append([query, document])

    scores = reranker.predict(pairs)

    ranked = sorted(
        zip(documents, scores),
        key=lambda item: item[1],
        reverse=True
    )

    return [document for document, score in ranked[:top_k]]