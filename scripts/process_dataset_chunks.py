
import json
from src.dataset_chunk_validator import validate_chunked_dataset
from pathlib import Path
from pprint import pprint
from src.chunk_storage import save_chunked_dataset
from src.chunking_pipeline import (
    process_dataset_chunks
)


def main():

    input_path = Path(
        "data/processed/processed_documents.json"
    )

    if not input_path.exists():

        raise FileNotFoundError(
            f"Processed dataset not found: {input_path}"
        )

    data = json.loads(
        input_path.read_text(encoding="utf-8")
    )

    documents = data["documents"]

    result = process_dataset_chunks(
        documents=documents,
        max_child_size=100,
        min_child_size=10,
        similarity_threshold=0.25,
        threshold_mode="dynamic",
        percentile=20.0,
        verbose=True
    )

    statistics = result["dataset_statistics"]

    print("=" * 60)

    print("FULL DATASET CHUNKING SUMMARY")

    print("=" * 60)

    pprint(statistics)

    if result["failed_documents"]:

        print("=" * 60)

        print("FAILED DOCUMENTS")

        print("=" * 60)

        for failure in result["failed_documents"]:

            pprint(failure)

    assert statistics["all_documents_validated"], (
        "Some documents failed processing or validation"
    )

    assert (
        statistics["total_original_words"]
        == sum(
            len(document["text"].split())
            for document in documents
        )
    ), "Original word count mismatch"

    assert statistics["parent_content_preserved"]

    assert statistics["child_content_preserved"]

    assert (
        statistics["page_level_citations"]
        + statistics["document_level_citations"]
        == statistics["total_chunks"]
    ), "Citation coverage mismatch"

    print("=" * 60)

    print(
        "[SUCCESS] Full dataset chunking completed"
    )


    # Run global dataset validation

    global_report = validate_chunked_dataset(
        documents,
        result
    )

    result["global_validation"] = global_report

    print("=" * 60)

    print("GLOBAL DATASET VALIDATION REPORT")

    print("=" * 60)

    pprint(global_report)

    assert global_report["validation_passed"], (
        "Global dataset validation failed"
    )

    print(
        "[SUCCESS] Global dataset validation passed"
    )


    # Save validated dataset

    storage_report = save_chunked_dataset(
        chunked_dataset=result,
        output_directory="data/processed",
        dataset_version=data.get(
            "dataset_version",
            "2.1"
        )
    )

    print("=" * 60)

    print("CHUNK STORAGE REPORT")

    print("=" * 60)

    pprint(storage_report)

    assert storage_report["all_files_verified"]

    assert storage_report["total_files_saved"] == 4

    print(
        "[SUCCESS] All chunk files saved "
        "and verified"
    )


    print("=" * 60)


if __name__ == "__main__":

    main()
