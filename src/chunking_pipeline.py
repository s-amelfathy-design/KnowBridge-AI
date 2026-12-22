
from time import perf_counter

from src.chunking_engine import (
    hierarchical_chunking
)

from src.chunk_metadata import (
    propagate_document_metadata,
    validate_chunk_metadata
)

from src.citation_tracker import (
    attach_citation_metadata,
    validate_citation_metadata
)

from collections import Counter
from src.embedding_service import load_embedding_model

def process_document_chunks(
    document: dict,
    max_child_size: int = 100,
    min_child_size: int = 10,
    similarity_threshold: float = 0.25,
    threshold_mode: str = "dynamic",
    percentile: float = 20.0
) -> dict:
    """Generate and validate hierarchical chunks for one document."""

    start_time = perf_counter()

    # Step 1: Validate input document

    if not isinstance(document, dict):

        raise TypeError(
            "Document must be a dictionary"
        )

    document_id = document.get("document_id")

    text = document.get("text")

    if (
        not isinstance(document_id, str)
        or not document_id.strip()
    ):

        raise ValueError(
            "Missing document ID"
        )

    if (
        not isinstance(text, str)
        or not text.strip()
    ):

        raise ValueError(
            f"Empty document text: {document_id}"
        )

    stage_timings = {}

    # Step 2: Generate hierarchical chunks

    stage_start = perf_counter()

    result = hierarchical_chunking(
        text=text,
        document_id=document_id,
        max_child_size=max_child_size,
        min_child_size=min_child_size,
        similarity_threshold=similarity_threshold,
        threshold_mode=threshold_mode,
        percentile=percentile
    )

    stage_timings["hierarchical_chunking"] = round(
        perf_counter() - stage_start,
        4
    )

    relationship_report = result["validation"]

    if not relationship_report["validation_passed"]:

        raise ValueError(
            f"Relationship validation failed: "
            f"{document_id} | "
            f"{relationship_report['errors']}"
        )

    # Step 3: Propagate document metadata

    stage_start = perf_counter()

    result = propagate_document_metadata(
        document,
        result
    )

    stage_timings["metadata_propagation"] = round(
        perf_counter() - stage_start,
        4
    )

    # Step 4: Validate document metadata

    stage_start = perf_counter()

    metadata_report = validate_chunk_metadata(
        document,
        result
    )

    stage_timings["metadata_validation"] = round(
        perf_counter() - stage_start,
        4
    )

    if not metadata_report["validation_passed"]:

        raise ValueError(
            f"Metadata validation failed: "
            f"{document_id} | "
            f"{metadata_report['errors']}"
        )

    # Step 5: Generate citation metadata

    stage_start = perf_counter()

    result = attach_citation_metadata(
        document,
        result
    )

    stage_timings["citation_generation"] = round(
        perf_counter() - stage_start,
        4
    )

    # Step 6: Validate citation metadata

    stage_start = perf_counter()

    citation_report = validate_citation_metadata(
        document,
        result
    )

    stage_timings["citation_validation"] = round(
        perf_counter() - stage_start,
        4
    )

    if not citation_report["validation_passed"]:

        raise ValueError(
            f"Citation validation failed: "
            f"{document_id} | "
            f"{citation_report['errors']}"
        )

    # Step 7: Store validation reports

    result["validation_reports"] = {

        "relationships": relationship_report,

        "metadata": metadata_report,

        "citations": citation_report
    }

    # Step 8: Store pipeline statistics

    result["pipeline_statistics"] = {

        "document_id": document_id,

        "source": document.get("source"),

        "file_type": document["metadata"].get(
            "file_type"
        ),

        "processing_status": "success",

        "total_parents": len(result["parents"]),

        "total_children": len(result["children"]),

        "total_chunks": (
            len(result["parents"])
            + len(result["children"])
        ),

        "original_words": len(text.split()),

        "relationship_validation_passed": (
            relationship_report["validation_passed"]
        ),

        "metadata_validation_passed": (
            metadata_report["validation_passed"]
        ),

        "citation_validation_passed": (
            citation_report["validation_passed"]
        ),

        "all_validations_passed": (
            relationship_report["validation_passed"]
            and metadata_report["validation_passed"]
            and citation_report["validation_passed"]
        ),

        "stage_timings_seconds": stage_timings,

        "total_processing_seconds": round(
            perf_counter() - start_time,
            4
        )
    }

    return result


def process_dataset_chunks(
    documents: list[dict],
    max_child_size: int = 100,
    min_child_size: int = 10,
    similarity_threshold: float = 0.25,
    threshold_mode: str = "dynamic",
    percentile: float = 20.0,
    verbose: bool = True
) -> dict:
    """Process and validate hierarchical chunks for a full dataset."""

    if not isinstance(documents, list):
        raise TypeError("Documents must be a list")

    if not documents:
        raise ValueError("Dataset must not be empty")

    # Step 1: Validate dataset document IDs

    seen_document_ids = set()

    for document in documents:

        if not isinstance(document, dict):
            raise TypeError(
                "Each document must be a dictionary"
            )

        document_id = document.get("document_id")

        if (
            not isinstance(document_id, str)
            or not document_id.strip()
        ):
            raise ValueError("Missing document ID")

        if document_id in seen_document_ids:
            raise ValueError(
                f"Duplicate document ID: {document_id}"
            )

        seen_document_ids.add(document_id)

    # Step 2: Load embedding model once

    model_start = perf_counter()

    load_embedding_model()

    model_loading_seconds = (
        perf_counter() - model_start
    )

    dataset_start = perf_counter()

    successful_results = []

    failed_documents = []

    file_type_counts = Counter()

    department_counts = Counter()

    status_counts = Counter()

    total_documents = len(documents)

    if verbose:

        print("=" * 60)

        print(
            "KNOWBRIDGE AI - FULL DATASET CHUNKING"
        )

        print("=" * 60)

        print("Total documents:", total_documents)

        print(
            "Model loading seconds:",
            round(model_loading_seconds, 4)
        )

    # Step 3: Process each document independently

    for index, document in enumerate(
        documents,
        start=1
    ):

        document_id = document["document_id"]

        try:

            result = process_document_chunks(
                document=document,
                max_child_size=max_child_size,
                min_child_size=min_child_size,
                similarity_threshold=similarity_threshold,
                threshold_mode=threshold_mode,
                percentile=percentile
            )

            successful_results.append(result)

            metadata = document["metadata"]

            file_type = str(
                metadata.get("file_type")
                or "unknown"
            ).lower()

            department = (
                metadata.get("department")
                or "unknown"
            )

            status = (
                metadata.get("status")
                or "Unspecified"
            )

            file_type_counts[file_type] += 1

            department_counts[department] += 1

            status_counts[status] += 1

            stats = result["pipeline_statistics"]

            if verbose:

                print(
                    f"[{index}/{total_documents}] "
                    f"[SUCCESS] {document_id} | "
                    f"{file_type} | "
                    f"Parents: {stats['total_parents']} | "
                    f"Children: {stats['total_children']} | "
                    f"Time: "
                    f"{stats['total_processing_seconds']:.4f}s"
                )

        except Exception as error:

            failed_documents.append({

                "document_id": document_id,

                "source": document.get("source"),

                "error_type": type(error).__name__,

                "error_message": str(error)
            })

            if verbose:

                print(
                    f"[{index}/{total_documents}] "
                    f"[FAILED] {document_id} | "
                    f"{type(error).__name__}: {error}"
                )

    # Step 4: Calculate dataset statistics

    successful_documents = len(
        successful_results
    )

    failed_count = len(failed_documents)

    total_parents = sum(
        len(result["parents"])
        for result in successful_results
    )

    total_children = sum(
        len(result["children"])
        for result in successful_results
    )

    total_original_words = sum(
        result["statistics"]["original_words"]
        for result in successful_results
    )

    total_parent_words = sum(
        parent["word_count"]
        for result in successful_results
        for parent in result["parents"]
    )

    total_child_words = sum(
        child["word_count"]
        for result in successful_results
        for child in result["children"]
    )

    page_level_citations = sum(
        result["citation_statistics"]
        ["page_level_citations"]
        for result in successful_results
    )

    document_level_citations = sum(
        result["citation_statistics"]
        ["document_level_citations"]
        for result in successful_results
    )

    multi_page_citations = sum(
        result["citation_statistics"]
        ["multi_page_citations"]
        for result in successful_results
    )

    validated_documents = sum(
        result["pipeline_statistics"]
        ["all_validations_passed"]
        for result in successful_results
    )

    total_processing_seconds = (
        perf_counter() - dataset_start
    )

    dataset_statistics = {

        "total_documents": total_documents,

        "successful_documents": successful_documents,

        "failed_documents": failed_count,

        "validated_documents": validated_documents,

        "success_rate": round(
            successful_documents
            / total_documents * 100,
            2
        ),

        "total_parents": total_parents,

        "total_children": total_children,

        "total_chunks": (
            total_parents + total_children
        ),

        "total_original_words": (
            total_original_words
        ),

        "total_parent_words": total_parent_words,

        "total_child_words": total_child_words,

        "parent_content_preserved": (
            successful_documents > 0
            and total_parent_words
            == total_original_words
        ),

        "child_content_preserved": (
            successful_documents > 0
            and total_child_words
            == total_original_words
        ),

        "page_level_citations": (
            page_level_citations
        ),

        "document_level_citations": (
            document_level_citations
        ),

        "multi_page_citations": (
            multi_page_citations
        ),

        "file_type_distribution": dict(
            sorted(file_type_counts.items())
        ),

        "department_distribution": dict(
            sorted(department_counts.items())
        ),

        "status_distribution": dict(
            sorted(status_counts.items())
        ),

        "model_loading_seconds": round(
            model_loading_seconds,
            4
        ),

        "total_processing_seconds": round(
            total_processing_seconds,
            4
        ),

        "average_processing_seconds": round(
            total_processing_seconds
            / total_documents,
            4
        ),

        "all_documents_validated": (
            failed_count == 0
            and validated_documents
            == total_documents
        )
    }

    # Step 5: Return complete dataset result

    return {

        "chunking_strategy": (
            "hierarchical_semantic"
        ),

        "configuration": {

            "max_child_size": max_child_size,

            "min_child_size": min_child_size,

            "similarity_threshold": (
                similarity_threshold
            ),

            "threshold_mode": threshold_mode,

            "percentile": percentile
        },

        "documents": successful_results,

        "failed_documents": failed_documents,

        "dataset_statistics": dataset_statistics
    }
