
from collections import Counter

from src.chunk_metadata import validate_chunk_metadata

from src.citation_tracker import validate_citation_metadata


def validate_chunked_dataset(
    original_documents: list[dict],
    chunked_dataset: dict
) -> dict:
    """Validate hierarchical chunks across the entire dataset."""

    errors = []

    processed_documents = chunked_dataset["documents"]

    statistics = chunked_dataset["dataset_statistics"]

    # Step 1: Validate document coverage

    original_ids = [
        document["document_id"]
        for document in original_documents
    ]

    processed_ids = [
        document["document_id"]
        for document in processed_documents
    ]

    original_lookup = {
        document["document_id"]: document
        for document in original_documents
    }

    duplicate_original_ids = [
        document_id
        for document_id, count
        in Counter(original_ids).items()
        if count > 1
    ]

    duplicate_document_ids = [
        document_id
        for document_id, count
        in Counter(processed_ids).items()
        if count > 1
    ]

    missing_documents = sorted(
        set(original_ids) - set(processed_ids)
    )

    unexpected_documents = sorted(
        set(processed_ids) - set(original_ids)
    )

    if duplicate_original_ids:
        errors.append("Duplicate original document IDs")

    if duplicate_document_ids:
        errors.append("Duplicate processed document IDs")

    if missing_documents:
        errors.append(
            f"Missing documents: {missing_documents}"
        )

    if unexpected_documents:
        errors.append(
            f"Unexpected documents: {unexpected_documents}"
        )

    if chunked_dataset["failed_documents"]:
        errors.append("Dataset contains failed documents")

    # Step 2: Collect all parent and child chunks

    parents = [
        parent
        for document in processed_documents
        for parent in document["parents"]
    ]

    children = [
        child
        for document in processed_documents
        for child in document["children"]
    ]

    parent_ids = [
        parent["parent_id"]
        for parent in parents
    ]

    child_ids = [
        child["child_id"]
        for child in children
    ]

    duplicate_parent_ids = [
        parent_id
        for parent_id, count
        in Counter(parent_ids).items()
        if count > 1
    ]

    duplicate_child_ids = [
        child_id
        for child_id, count
        in Counter(child_ids).items()
        if count > 1
    ]

    if duplicate_parent_ids:
        errors.append("Duplicate global parent IDs")

    if duplicate_child_ids:
        errors.append("Duplicate global child IDs")

    if set(parent_ids) & set(child_ids):
        errors.append("Parent and child ID collision")

    parent_lookup = {
        parent["parent_id"]: parent
        for parent in parents
    }

    # Step 3: Validate global parent-child references

    orphan_children = []

    cross_document_references = []

    for child in children:

        parent = parent_lookup.get(
            child["parent_id"]
        )

        if parent is None:

            orphan_children.append(
                child["child_id"]
            )

            continue

        if (
            parent["document_id"]
            != child["document_id"]
        ):

            cross_document_references.append(
                child["child_id"]
            )

    if orphan_children:
        errors.append("Orphan children detected")

    if cross_document_references:
        errors.append(
            "Cross-document parent-child references detected"
        )

    referenced_parents = {
        child["parent_id"]
        for child in children
    }

    parents_without_children = sorted(
        set(parent_ids) - referenced_parents
    )

    if parents_without_children:
        errors.append("Parents without children detected")

    # Step 4: Validate child size constraints

    max_child_size = chunked_dataset[
        "configuration"
    ]["max_child_size"]

    invalid_child_sizes = [
        child["child_id"]
        for child in children
        if (
            child["word_count"]
            != len(child["text"].split())
            or not (
                0 < child["word_count"] <= max_child_size
            )
        )
    ]

    if invalid_child_sizes:
        errors.append("Invalid child sizes detected")

    # Step 5: Validate each document against original content

    content_mismatches = []

    metadata_failures = []

    citation_failures = []

    validated_documents = 0

    for document in processed_documents:

        document_id = document["document_id"]

        if document_id not in original_lookup:
            continue

        original = original_lookup[document_id]

        original_words = original["text"].split()

        parent_words = [
            word
            for parent in document["parents"]
            for word in parent["text"].split()
        ]

        child_words = [
            word
            for child in document["children"]
            for word in child["text"].split()
        ]

        content_valid = (
            parent_words == original_words
            and child_words == original_words
        )

        if not content_valid:
            content_mismatches.append(document_id)

        metadata_valid = False

        citation_valid = False

        try:

            metadata_report = validate_chunk_metadata(
                original,
                document
            )

            metadata_valid = metadata_report[
                "validation_passed"
            ]

        except Exception as error:

            errors.append(
                f"Metadata validation error: "
                f"{document_id} | {error}"
            )

        if not metadata_valid:
            metadata_failures.append(document_id)

        try:

            citation_report = validate_citation_metadata(
                original,
                document
            )

            citation_valid = citation_report[
                "validation_passed"
            ]

        except Exception as error:

            errors.append(
                f"Citation validation error: "
                f"{document_id} | {error}"
            )

        if not citation_valid:
            citation_failures.append(document_id)

        if (
            content_valid
            and metadata_valid
            and citation_valid
        ):

            validated_documents += 1

    if content_mismatches:
        errors.append("Document content mismatches detected")

    if metadata_failures:
        errors.append("Metadata validation failures detected")

    if citation_failures:
        errors.append("Citation validation failures detected")

    # Step 6: Recalculate global statistics

    all_chunks = parents + children

    total_original_words = sum(
        len(document["text"].split())
        for document in original_documents
    )

    total_parent_words = sum(
        len(parent["text"].split())
        for parent in parents
    )

    total_child_words = sum(
        len(child["text"].split())
        for child in children
    )

    page_level_citations = sum(
        chunk.get("citation", {}).get(
            "citation_type"
        ) == "page_level"
        for chunk in all_chunks
    )

    document_level_citations = sum(
        chunk.get("citation", {}).get(
            "citation_type"
        ) == "document_level"
        for chunk in all_chunks
    )

    recalculated_statistics = {

        "total_documents": len(original_documents),

        "successful_documents": len(processed_documents),

        "failed_documents": len(
            chunked_dataset["failed_documents"]
        ),

        "validated_documents": validated_documents,

        "total_parents": len(parents),

        "total_children": len(children),

        "total_chunks": len(all_chunks),

        "total_original_words": total_original_words,

        "total_parent_words": total_parent_words,

        "total_child_words": total_child_words,

        "page_level_citations": page_level_citations,

        "document_level_citations": document_level_citations
    }

    statistics_mismatches = []

    for field, actual_value in recalculated_statistics.items():

        if statistics.get(field) != actual_value:

            statistics_mismatches.append({
                "field": field,
                "reported": statistics.get(field),
                "actual": actual_value
            })

    if statistics_mismatches:
        errors.append("Global statistics mismatch")

    if (
        total_original_words != total_parent_words
        or total_original_words != total_child_words
    ):

        errors.append("Global word coverage mismatch")

    if (
        page_level_citations
        + document_level_citations
        != len(all_chunks)
    ):

        errors.append("Global citation coverage mismatch")

    # Step 7: Return global validation report

    return {

        "total_documents": len(original_documents),

        "validated_documents": validated_documents,

        "total_parents": len(parents),

        "total_children": len(children),

        "total_chunks": len(all_chunks),

        "unique_parent_ids": len(set(parent_ids)),

        "unique_child_ids": len(set(child_ids)),

        "duplicate_original_ids": duplicate_original_ids,

        "duplicate_document_ids": duplicate_document_ids,

        "duplicate_parent_ids": duplicate_parent_ids,

        "duplicate_child_ids": duplicate_child_ids,

        "missing_documents": missing_documents,

        "unexpected_documents": unexpected_documents,

        "orphan_children": orphan_children,

        "cross_document_references": cross_document_references,

        "parents_without_children": parents_without_children,

        "invalid_child_sizes": invalid_child_sizes,

        "content_mismatches": content_mismatches,

        "metadata_failures": metadata_failures,

        "citation_failures": citation_failures,

        "statistics_mismatches": statistics_mismatches,

        "total_original_words": total_original_words,

        "total_parent_words": total_parent_words,

        "total_child_words": total_child_words,

        "total_errors": len(errors),

        "validation_passed": len(errors) == 0,

        "errors": errors
    }
