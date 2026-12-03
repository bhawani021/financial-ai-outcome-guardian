from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
    MarkdownHeaderTextSplitter
)


def fixed_size_chunking(text, size=200):
    chunks = []

    for index in range(0, len(text), size):
        chunks.append(text[index:index + size])

    return chunks


def sliding_window_chunking(text, size=200, overlap=50):
    chunks = []

    step = size - overlap

    for index in range(0, len(text), step):
        chunks.append(text[index:index + size])

    return chunks


def recursive_chunking(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=50
    )

    return splitter.split_text(text)


def structure_based_chunking(text):
    splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=[
            ("#", "document"),
            ("##", "section")
        ],
        strip_headers=False
    )

    documents = splitter.split_text(text)

    return [document.page_content for document in documents]


def semantic_chunking(text, embedding_model, threshold=0.5):
    sentences = [
        sentence.strip()
        for sentence in text.split(".")
        if sentence.strip()
    ]

    if not sentences:
        return []

    embeddings = embedding_model.encode(
        sentences,
        normalize_embeddings=True
    )

    chunks = []
    current_chunk = sentences[0]

    for index in range(1, len(sentences)):
        similarity = embeddings[index - 1] @ embeddings[index]

        if similarity < threshold:
            chunks.append(current_chunk)
            current_chunk = sentences[index]
        else:
            current_chunk += ". " + sentences[index]

    chunks.append(current_chunk)

    return chunks