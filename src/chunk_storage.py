
import json

from pathlib import Path
from datetime import datetime, timezone


def write_json_file(
    data: dict,
    output_path: Path
) -> dict:
    """Save JSON data and verify serialization integrity."""

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    temporary_path = output_path.with_suffix(
        output_path.suffix + ".tmp"
    )

    try:

        # Write to a temporary file first

        with temporary_path.open(
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                ensure_ascii=False,
                indent=2,
                allow_nan=False
            )

        # Verify saved content before replacement

        with temporary_path.open(
            "r",
            encoding="utf-8"
        ) as file:

            loaded_data = json.load(file)

        if loaded_data != data:

            raise ValueError(
                f"JSON integrity check failed: "
                f"{output_path}"
            )

        # Replace the destination file

        temporary_path.replace(output_path)

    finally:

        if temporary_path.exists():
            temporary_path.unlink()

    file_size = output_path.stat().st_size

    return {
        "file_name": output_path.name,
        "file_path": output_path.as_posix(),
        "size_bytes": file_size,
        "size_kb": round(file_size / 1024, 2),
        "size_mb": round(
            file_size / (1024 * 1024),
            4
        ),
        "integrity_verified": True
    }


def save_chunked_dataset(
    chunked_dataset: dict,
    output_directory: str = "data/processed",
    dataset_version: str = "2.1"
) -> dict:
    """Persist validated hierarchical chunks and reports."""

    # Step 1: Validate dataset readiness

    if not isinstance(chunked_dataset, dict):

        raise TypeError(
            "Chunked dataset must be a dictionary"
        )

    global_validation = chunked_dataset.get(
        "global_validation"
    )

    if (
        not isinstance(global_validation, dict)
        or not global_validation.get(
            "validation_passed"
        )
    ):

        raise ValueError(
            "Dataset must pass global validation "
            "before saving"
        )

    if chunked_dataset["failed_documents"]:

        raise ValueError(
            "Cannot save dataset containing "
            "failed documents"
        )

    statistics = chunked_dataset[
        "dataset_statistics"
    ]

    if not statistics["all_documents_validated"]:

        raise ValueError(
            "Not all documents passed validation"
        )

    # Step 2: Flatten parent and child collections

    documents = chunked_dataset["documents"]

    parents = [
        parent
        for document in documents
        for parent in document["parents"]
    ]

    children = [
        child
        for document in documents
        for child in document["children"]
    ]

    if len(parents) != statistics["total_parents"]:

        raise ValueError(
            "Parent count mismatch"
        )

    if len(children) != statistics["total_children"]:

        raise ValueError(
            "Child count mismatch"
        )

    # Step 3: Define shared dataset information

    created_at = datetime.now(
        timezone.utc
    ).isoformat()

    shared_information = {
        "project": "KnowBridge AI",
        "company": "NovaTech Solutions",
        "schema_version": "1.0",
        "dataset_version": dataset_version,
        "created_at": created_at,
        "chunking_strategy": (
            chunked_dataset["chunking_strategy"]
        ),
        "configuration": (
            chunked_dataset["configuration"]
        ),
        "total_documents": len(documents)
    }

    # Step 4: Build parent chunk payload

    parent_payload = {
        **shared_information,
        "chunk_level": "parent",
        "total_chunks": len(parents),
        "total_words": sum(
            parent["word_count"]
            for parent in parents
        ),
        "chunks": parents
    }

    # Step 5: Build child chunk payload

    child_payload = {
        **shared_information,
        "chunk_level": "child",
        "total_chunks": len(children),
        "total_words": sum(
            child["word_count"]
            for child in children
        ),
        "chunks": children
    }

    # Step 6: Build complete dataset snapshot

    complete_payload = {
        **shared_information,
        **chunked_dataset
    }

    # Step 7: Build analytics report

    report_payload = {
        **shared_information,

        "dataset_statistics": statistics,

        "global_validation": global_validation,

        "document_statistics": [
            document["pipeline_statistics"]
            for document in documents
        ]
    }

    # Step 8: Save all output files

    output_directory = Path(
        output_directory
    )

    files_to_save = [
        (
            "parent_chunks.json",
            parent_payload
        ),
        (
            "child_chunks.json",
            child_payload
        ),
        (
            "chunked_dataset.json",
            complete_payload
        ),
        (
            "chunking_report.json",
            report_payload
        )
    ]

    saved_files = []

    for file_name, payload in files_to_save:

        file_report = write_json_file(
            payload,
            output_directory / file_name
        )

        saved_files.append(file_report)

    # Step 9: Calculate storage statistics

    total_size_bytes = sum(
        file["size_bytes"]
        for file in saved_files
    )

    return {
        "storage_status": "success",

        "output_directory": (
            output_directory.as_posix()
        ),

        "total_files_saved": len(saved_files),

        "total_documents": len(documents),

        "total_parents": len(parents),

        "total_children": len(children),

        "total_chunks": (
            len(parents) + len(children)
        ),

        "total_size_bytes": total_size_bytes,

        "total_size_mb": round(
            total_size_bytes / (1024 * 1024),
            4
        ),

        "all_files_verified": all(
            file["integrity_verified"]
            for file in saved_files
        ),

        "saved_files": saved_files
    }
