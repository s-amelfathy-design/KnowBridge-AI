
import json
from pathlib import Path

from src.chunking_engine import (
    structure_aware_chunking,
    group_chunks_by_parent,
    structure_aware_semantic_chunking
)


BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_FILE = (
    BASE_DIR
    / "data"
    / "processed"
    / "processed_documents.json"
)


def normalize_for_comparison(text: str) -> str:
    """Normalize whitespace for content comparison."""

    return " ".join(text.split())


def validate_structural_semantic():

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

    # Build the original structural groups
    structural_chunks = structure_aware_chunking(
        text,
        chunk_size=100
    )

    groups = group_chunks_by_parent(
        structural_chunks
    )

    # Generate structure-aware semantic chunks
    chunks = structure_aware_semantic_chunking(
        text,
        max_chunk_size=100,
        min_chunk_size=10,
        threshold_mode="dynamic"
    )

    print("=" * 60)
    print("KNOWBRIDGE AI - STRUCTURAL SEMANTIC VALIDATION")
    print("=" * 60)

    print("Document ID:", document["document_id"])
    print("Total groups:", len(groups))
    print("Total chunks:", len(chunks))

    failed_groups = 0

    valid_group_indices = {
        group["group_index"]
        for group in groups
    }

    invalid_group_references = sum(
        chunk["group_index"] not in valid_group_indices
        for chunk in chunks
    )

    # Validate each structural group independently
    for group in groups:

        group_chunks = [
            chunk for chunk in chunks
            if chunk["group_index"] == group["group_index"]
        ]

        reconstructed_text = " ".join(
            chunk["text"]
            for chunk in group_chunks
        )

        content_valid = (
            normalize_for_comparison(reconstructed_text)
            == normalize_for_comparison(group["text"])
        )

        parent_valid = all(
            chunk["parent_heading"] == group["parent_heading"]
            for chunk in group_chunks
        )

        headings_valid = all(
            chunk["group_section_headings"]
            == group["section_headings"]
            for chunk in group_chunks
        )

        size_valid = all(
            0 < chunk["word_count"] <= 100
            and chunk["word_count"]
            == len(chunk["text"].split())
            for chunk in group_chunks
        )

        group_valid = (
            bool(group_chunks)
            and content_valid
            and parent_valid
            and headings_valid
            and size_valid
        )

        if not group_valid:
            failed_groups += 1

        print("\n" + "-" * 60)

        print("Group:", group["group_index"])
        print("Parent:", group["parent_heading"])
        print("Chunks:", len(group_chunks))
        print("Content preserved:", content_valid)
        print("Parent metadata valid:", parent_valid)
        print("Section metadata valid:", headings_valid)
        print("Chunk sizes valid:", size_valid)

        print(
            "Status:",
            "PASSED" if group_valid else "FAILED"
        )

    # Validate full document reconstruction
    reconstructed_document = " ".join(
        chunk["text"]
        for chunk in chunks
    )

    full_content_valid = (
        normalize_for_comparison(reconstructed_document)
        == normalize_for_comparison(text)
    )

    # Validate chunk indices
    indices_valid = [
        chunk["chunk_index"]
        for chunk in chunks
    ] == list(range(len(chunks)))

    print("\n" + "=" * 60)
    print("VALIDATION SUMMARY")
    print("=" * 60)

    print("Total groups:", len(groups))
    print("Passed groups:", len(groups) - failed_groups)
    print("Failed groups:", failed_groups)
    print("Invalid group references:", invalid_group_references)
    print("Full content preserved:", full_content_valid)
    print("Sequential chunk indices:", indices_valid)

    assert failed_groups == 0, "Structural validation failed"

    assert invalid_group_references == 0, (
        "Invalid group references"
    )

    assert full_content_valid, "Document content was lost"
    assert indices_valid, "Invalid chunk indices"

    print("\n[SUCCESS] All structural validations passed")


if __name__ == "__main__":
    validate_structural_semantic()
