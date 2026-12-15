
import json
from pathlib import Path

import numpy as np

from src.chunking_engine import hierarchical_chunking

from src.embedding_service import generate_embeddings

from src.context_expansion import (
    build_parent_lookup,
    expand_retrieved_children
)


BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_FILE = (
    BASE_DIR
    / "data"
    / "processed"
    / "processed_documents.json"
)


TEST_QUERIES = [
    {
        "query": "What is the annual employee training budget?",
        "expected_parent": "HR-201-P006"
    },
    {
        "query": "How many weeks of paid maternity leave are available?",
        "expected_parent": "HR-201-P005"
    },
    {
        "query": "What are the flexible working hours?",
        "expected_parent": "HR-201-P004"
    },
    {
        "query": "When are annual salary reviews conducted?",
        "expected_parent": "HR-201-P003"
    },
    {
        "query": "What are the requirements for employee promotion?",
        "expected_parent": "HR-201-P007"
    },
    {
        "query": "Who must approve external certification exams?",
        "expected_parent": "HR-201-P006"
    },
    {
        "query": "How many days of paid paternity leave are provided?",
        "expected_parent": "HR-201-P005"
    },
    {
        "query": "What are the mandatory core availability hours?",
        "expected_parent": "HR-201-P004"
    },
    {
        "query": "What percentage of annual salary can be paid as a performance bonus?",
        "expected_parent": "HR-201-P003"
    },
    {
        "query": "When are promotion reviews conducted?",
        "expected_parent": "HR-201-P007"
    }
]


def evaluate_hierarchical_retrieval(
    top_k: int = 3
):

    with PROCESSED_FILE.open(
        "r",
        encoding="utf-8"
    ) as file:
        data = json.load(file)

    document = next(
        doc for doc in data["documents"]
        if doc["document_id"] == "HR-201"
    )

    result = hierarchical_chunking(
        document["text"],
        document["document_id"]
    )

    parents = result["parents"]
    children = result["children"]

    parent_lookup = build_parent_lookup(
        parents
    )

    # Generate child embeddings once
    child_texts = [
        child["text"]
        for child in children
    ]

    child_embeddings = generate_embeddings(
        child_texts
    )

    # Generate all query embeddings
    query_embeddings = generate_embeddings([
        test["query"]
        for test in TEST_QUERIES
    ])

    print("=" * 60)
    print("KNOWBRIDGE AI - HIERARCHICAL RETRIEVAL EVALUATION")
    print("=" * 60)

    print("Document:", document["document_id"])
    print("Indexed children:", len(children))
    print("Available parents:", len(parents))
    print("Total test queries:", len(TEST_QUERIES))
    print("Top K:", top_k)

    hits_at_1 = 0
    hits_at_k = 0
    reciprocal_ranks = []

    for test_index, test in enumerate(
        TEST_QUERIES
    ):

        query = test["query"]

        expected_parent = test[
            "expected_parent"
        ]

        query_embedding = query_embeddings[
            test_index
        ]

        # Dot product equals cosine similarity
        # because embeddings are normalized
        scores = (
            child_embeddings @ query_embedding
        )

        ranked_indices = np.argsort(
            -scores,
            kind="stable"
        )[:top_k]

        retrieved_children = []

        retrieved_parent_ids = []

        print("\n" + "-" * 60)
        print(f"QUERY {test_index + 1}: {query}")
        print("Expected parent:", expected_parent)

        for rank, index in enumerate(
            ranked_indices,
            start=1
        ):

            child = children[int(index)]

            retrieved_children.append(child)

            retrieved_parent_ids.append(
                child["parent_id"]
            )

            print(
                f"Rank {rank}: "
                f"{child['child_id']} | "
                f"Score: {float(scores[index]):.4f}"
            )

        # Find the first correct parent match
        correct_rank = next(
            (
                rank
                for rank, parent_id in enumerate(
                    retrieved_parent_ids,
                    start=1
                )
                if parent_id == expected_parent
            ),
            None
        )

        if correct_rank == 1:
            hits_at_1 += 1

        if correct_rank is not None:

            hits_at_k += 1

            reciprocal_ranks.append(
                1 / correct_rank
            )

        else:

            reciprocal_ranks.append(0.0)

        # Expand and deduplicate retrieved context
        expanded = expand_retrieved_children(
            retrieved_children,
            parent_lookup
        )

        print("Correct rank:", correct_rank)

        print(
            "Unique expanded parents:",
            expanded["statistics"]["unique_parents"]
        )

        print(
            "Optimized context words:",
            expanded["statistics"]["optimized_parent_words"]
        )

        print(
            "Retrieval status:",
            "HIT" if correct_rank else "MISS"
        )

    # Final evaluation metrics
    total_queries = len(TEST_QUERIES)

    hit_rate_at_1 = (
        hits_at_1 / total_queries
    )

    hit_rate_at_k = (
        hits_at_k / total_queries
    )

    mrr_at_k = (
        sum(reciprocal_ranks) / total_queries
    )

    print("\n" + "=" * 60)
    print("RETRIEVAL EVALUATION SUMMARY")
    print("=" * 60)

    print("Total queries:", total_queries)

    print("Hits@1:", hits_at_1)

    print(f"Hits@{top_k}:", hits_at_k)

    print(
        "Hit Rate@1:",
        f"{hit_rate_at_1 * 100:.2f}%"
    )

    print(
        f"Hit Rate@{top_k}:",
        f"{hit_rate_at_k * 100:.2f}%"
    )

    print(
        f"Recall@{top_k}:",
        f"{hit_rate_at_k * 100:.2f}%"
    )

    print(
        f"MRR@{top_k}:",
        round(mrr_at_k, 4)
    )

    print(
        "Missed queries:",
        total_queries - hits_at_k
    )

    print("\n[SUCCESS] Retrieval evaluation completed")


if __name__ == "__main__":
    evaluate_hierarchical_retrieval(
        top_k=3
    )
