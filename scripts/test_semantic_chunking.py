
import json
from pathlib import Path
from statistics import mean
from time import perf_counter

from src.chunking_engine import semantic_chunking


BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_FILE = (
    BASE_DIR
    / "data"
    / "processed"
    / "processed_documents.json"
)


def test_semantic_chunking():

    with PROCESSED_FILE.open(
        "r",
        encoding="utf-8"
    ) as file:
        data = json.load(file)

    document = next(
        doc for doc in data["documents"]
        if doc["document_id"] == "HR-201"
    )

    text = document["text"]

    original_words = len(text.split())

    print("=" * 60)
    print("KNOWBRIDGE AI - SEMANTIC CHUNKING TEST")
    print("=" * 60)

    print("Document:", document["metadata"]["title"])
    print("Document ID:", document["document_id"])
    print("Original words:", original_words)

    for mode in ["fixed", "dynamic"]:

        start_time = perf_counter()

        chunks = semantic_chunking(
            text,
            similarity_threshold=0.25,
            max_chunk_size=100,
            min_chunk_size=10,
            threshold_mode=mode,
            percentile=20
        )

        elapsed_time = perf_counter() - start_time

        word_counts = [
            chunk["word_count"]
            for chunk in chunks
        ]

        reconstructed_text = " ".join(
            chunk["text"]
            for chunk in chunks
        )

        content_preserved = (
            " ".join(reconstructed_text.split())
            == " ".join(text.split())
        )

        print("\n" + "=" * 60)
        print(f"MODE: {mode.upper()}")
        print("=" * 60)

        print(
            "Effective threshold:",
            round(chunks[0]["similarity_threshold"], 5)
        )

        print("Total chunks:", len(chunks))
        print("Total words:", sum(word_counts))
        print("Average chunk size:", round(mean(word_counts), 2))
        print("Minimum chunk size:", min(word_counts))
        print("Maximum chunk size:", max(word_counts))

        print(
            "Chunks below 10 words:",
            sum(count < 10 for count in word_counts)
        )

        print(
            "Chunks above 100 words:",
            sum(count > 100 for count in word_counts)
        )

        print("Content preserved:", content_preserved)
        print("Execution time:", round(elapsed_time, 3), "seconds")

        print("\nCHUNK PREVIEWS")

        for chunk in chunks:

            print(
                f"\nChunk {chunk['chunk_index']} "
                f"| Words: {chunk['word_count']}"
            )

            print(chunk["text"][:180])

        assert content_preserved, "Content was lost"
        assert max(word_counts) <= 100, "Chunk size exceeded"
        assert sum(word_counts) == original_words, "Word count mismatch"

        print("\n[SUCCESS] Validation passed")


if __name__ == "__main__":
    test_semantic_chunking()
