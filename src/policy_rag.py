import chromadb

from pathlib import Path
from langchain_text_splitters import MarkdownHeaderTextSplitter
from sentence_transformers import SentenceTransformer
"""

Embedding - Dense Single-Vector Embedding. 
          [ 
            all-MiniLM-L6-v2, dimensions: 384
            model size: ~ 90 MB (FP32)
            parameters: 22.7 million
          ]

Chunking - Structure-based chunking, MarkdownHeaderTextSplitter

Ingestion — Structure-Based Document Ingestion
Retrieval — Dense Semantic Retrieval

Component	            Selected technique
Document                format	Markdown
Ingestion	            Structure-based ingestion
Chunking	            MarkdownHeaderTextSplitter
Embedding	            Dense single-vector
Embedding   model	    all-MiniLM-L6-v2
Vector dimensions	    384
Vector database	        ChromaDB (in-memory)
Indexing algorithm	    HNSW
Search algorithm	    Approximate Nearest Neighbor (ANN)
Distance metric	        Cosine distance
Retrieval	            Dense semantic search
Metadata filtering	    Optional
Top K	                3
Reranking	            Not enabled in main pipeline
Generation model	    Llama 3.2 3B

FROM: langchain_text_splitters

    "CharacterTextSplitter",
    "ElementType",
    "ExperimentalMarkdownSyntaxTextSplitter",
    "HTMLHeaderTextSplitter",
    "HTMLSectionSplitter",
    "HTMLSemanticPreservingSplitter",
    "HeaderType",
    "JSFrameworkTextSplitter",
    "KonlpyTextSplitter",
    "Language",
    "LatexTextSplitter",
    "LineType",
    "MarkdownHeaderTextSplitter",
    "MarkdownTextSplitter",
    "NLTKTextSplitter",
    "PythonCodeTextSplitter",
    "RecursiveCharacterTextSplitter",
    "RecursiveJsonSplitter",
    "SentenceTransformersTokenTextSplitter",
    "SpacyTextSplitter",
    "TextSplitter",
    "TokenTextSplitter",
    "Tokenizer",
    "split_text_on_tokens",
"""

class PolicyRAG:

    def __init__(self):
        self.embedding_model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        self.client = chromadb.EphemeralClient()

        self.collection = self.client.get_or_create_collection(
            name="financial_policies",
            metadata={"hnsw:space": "cosine"}
        )

    def ingest(self, directory="data/policies"):
        splitter = MarkdownHeaderTextSplitter(
            headers_to_split_on=[
                ("#", "document"),
                ("##", "section")
            ],
            strip_headers=False
        )

        for file in sorted(Path(directory).glob("*.md")):
            content = file.read_text()

            chunks = splitter.split_text(content)

            for index, chunk in enumerate(chunks):
                text = chunk.page_content

                embedding = self.embedding_model.encode(
                    text
                ).tolist()

                self.collection.upsert(
                    ids=[f"{file.stem}_{index}"],
                    documents=[text],
                    embeddings=[embedding],
                    metadatas=[{
                        "source": file.name,
                        "category": file.stem,
                        "section": chunk.metadata.get(
                            "section", ""
                        )
                    }]
                )

    def retrieve(self, query, top_k=3, category=None):
        count = self.collection.count()

        if count == 0:
            return []

        embedding = self.embedding_model.encode(
            query
        ).tolist()

        filters = None

        if category:
            filters = {"category": category}

        results = self.collection.query(
            query_embeddings=[embedding],
            n_results=min(top_k, count),
            where=filters
        )

        policies = []

        for index, document in enumerate(
            results["documents"][0]
        ):
            policies.append({
                "text": document,
                "source": results["metadatas"][0][index]["source"],
                "section": results["metadatas"][0][index]["section"],
                "distance": results["distances"][0][index]
            })

        return policies
