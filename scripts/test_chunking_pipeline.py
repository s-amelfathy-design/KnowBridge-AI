
import json

from pathlib import Path
from copy import deepcopy
from time import perf_counter

from src.chunking_pipeline import (
    process_document_chunks
)

from src.embedding_service import (
    load_embedding_model
)


def load_documents():

    path = Path(
        "data/processed/processed_documents.json"
    )

    data = json.loads(
        path.read_text(encoding="utf-8")
    )

    return data["documents"]


def get_word_count(document):

    return len(document["text"].split())


def get_file_type(document):

    return str(
        document["metadata"].get("file_type", "")
    ).lower()


def select_test_documents(documents):

    pdf_documents = [
        document
        for document in documents
        if get_file_type(document) == "pdf"
    ]

    docx_documents = [
        document
        for document in documents
        if get_file_type(document) == "docx"
    ]

    txt_documents = [
        document
        for document in documents
        if get_file_type(document) == "txt"
    ]

    archived_documents = [
        document
        for document in documents
        if str(
            document["metadata"].get("status", "")
        ).lower() == "archived"
    ]

    handbook = next(
        document
        for document in pdf_documents
        if document["document_id"] == "HR-201"
    )

    single_page_pdf = next(
        document
        for document in pdf_documents
        if len(document["pages"]) == 1
    )

    return [

        (
            "TC01",
            "Multi-page PDF",
            handbook
        ),

        (
            "TC02",
            "Single-page PDF",
            single_page_pdf
        ),

        (
            "TC03",
            "Longest DOCX",
            max(
                docx_documents,
                key=get_word_count
            )
        ),

        (
            "TC04",
            "Shortest DOCX",
            min(
                docx_documents,
                key=get_word_count
            )
        ),

        (
            "TC05",
            "Longest TXT",
            max(
                txt_documents,
                key=get_word_count
            )
        ),

        (
            "TC06",
            "Shortest TXT",
            min(
                txt_documents,
                key=get_word_count
            )
        ),

        (
            "TC07",
            "Archived document",
            archived_documents[0]
        )
    ]


def run_pipeline_test(
    test_id,
    test_name,
    document
):

    print("-" * 60)

    document_id = document["document_id"]

    file_type = get_file_type(document)

    print("Test ID:", test_id)

    print("Test name:", test_name)

    print("Document ID:", document_id)

    print("File type:", file_type)

    print(
        "Document status:",
        document["metadata"].get("status")
    )

    print(
        "Original words:",
        get_word_count(document)
    )

    original_document = deepcopy(document)

    try:

        result = process_document_chunks(
            document
        )

        pipeline_stats = result[
            "pipeline_statistics"
        ]

        citation_stats = result[
            "citation_statistics"
        ]

        parents = result["parents"]

        children = result["children"]

        all_chunks = parents + children

        # Validate pipeline success

        assert (
            pipeline_stats["processing_status"]
            == "success"
        )

        assert pipeline_stats[
            "all_validations_passed"
        ]

        assert len(parents) > 0

        assert len(children) > 0

        # Validate content preservation

        original_words = document["text"].split()

        parent_words = [
            word
            for parent in parents
            for word in parent["text"].split()
        ]

        child_words = [
            word
            for child in children
            for word in child["text"].split()
        ]

        assert parent_words == original_words

        assert child_words == original_words

        # Validate child size limits

        assert all(
            0 < child["word_count"] <= 100
            for child in children
        )

        # Validate metadata preservation

        assert all(
            chunk["metadata"]["status"]
            == document["metadata"].get("status")
            for chunk in all_chunks
        )

        assert all(
            chunk["metadata"]["version"]
            == document["metadata"].get("version")
            for chunk in all_chunks
        )

        assert all(
            chunk["metadata"]["access_level"]
            == document["metadata"].get(
                "access_level"
            )
            for chunk in all_chunks
        )

        # Validate citation type by file format

        expected_citation_type = (
            "page_level"
            if file_type == "pdf"
            else "document_level"
        )

        assert all(
            chunk["citation"]["citation_type"]
            == expected_citation_type
            for chunk in all_chunks
        )

        if file_type == "pdf":

            valid_pages = {
                page["page_number"]
                for page in document["pages"]
                if page["word_count"] > 0
            }

            for chunk in all_chunks:

                citation = chunk["citation"]

                assert citation["page_numbers"]

                assert all(
                    page in valid_pages
                    for page in citation["page_numbers"]
                )

                assert (
                    citation["mapped_word_count"]
                    == chunk["word_count"]
                )

        else:

            for chunk in all_chunks:

                citation = chunk["citation"]

                assert citation["page_numbers"] == []

                assert citation["start_page"] is None

                assert citation["end_page"] is None

                assert citation["page_count"] == 0

                assert citation["page_spans"] == []

                assert citation["mapped_word_count"] == 0

        # Validate original document immutability

        assert document == original_document

        print("Total parents:", len(parents))

        print("Total children:", len(children))

        print(
            "Page-level citations:",
            citation_stats["page_level_citations"]
        )

        print(
            "Document-level citations:",
            citation_stats["document_level_citations"]
        )

        print("Content preserved: True")

        print("Metadata preserved: True")

        print("Citation type valid: True")

        print("Original document unchanged: True")

        print(
            "Processing seconds:",
            pipeline_stats["total_processing_seconds"]
        )

        print("Test status: PASSED")

        return {
            "test_id": test_id,
            "document_id": document_id,
            "file_type": file_type,
            "passed": True,
            "parents": len(parents),
            "children": len(children),
            "processing_seconds": (
                pipeline_stats[
                    "total_processing_seconds"
                ]
            )
        }

    except Exception as error:

        print("Error:", repr(error))

        print("Test status: FAILED")

        return {
            "test_id": test_id,
            "document_id": document_id,
            "file_type": file_type,
            "passed": False,
            "error": repr(error)
        }


def main():

    documents = load_documents()

    test_documents = select_test_documents(
        documents
    )

    # Load the model before measuring pipeline performance

    model_start = perf_counter()

    load_embedding_model()

    model_loading_seconds = (
        perf_counter() - model_start
    )

    print("=" * 60)

    print(
        "KNOWBRIDGE AI - MULTI-FORMAT PIPELINE TESTING"
    )

    print("=" * 60)

    print(
        "Model loading seconds:",
        round(model_loading_seconds, 4)
    )

    results = []

    for (
        test_id,
        test_name,
        document
    ) in test_documents:

        result = run_pipeline_test(
            test_id,
            test_name,
            document
        )

        results.append(result)

    passed_results = [
        result
        for result in results
        if result["passed"]
    ]

    total_tests = len(results)

    passed_tests = len(passed_results)

    failed_tests = total_tests - passed_tests

    total_processing_seconds = sum(
        result["processing_seconds"]
        for result in passed_results
    )

    print("=" * 60)

    print("MULTI-FORMAT TESTING SUMMARY")

    print("=" * 60)

    print("Total tests:", total_tests)

    print("Passed tests:", passed_tests)

    print("Failed tests:", failed_tests)

    print(
        f"Success rate: "
        f"{passed_tests / total_tests * 100:.2f}%"
    )

    print(
        "Successful file formats:",
        sorted({
            result["file_type"]
            for result in passed_results
        })
    )

    print(
        "Total generated parents:",
        sum(
            result["parents"]
            for result in passed_results
        )
    )

    print(
        "Total generated children:",
        sum(
            result["children"]
            for result in passed_results
        )
    )

    print(
        "Total processing seconds:",
        round(total_processing_seconds, 4)
    )

    if passed_tests:

        print(
            "Average processing seconds:",
            round(
                total_processing_seconds
                / passed_tests,
                4
            )
        )

    assert failed_tests == 0, (
        "Some pipeline tests failed"
    )

    print(
        "[SUCCESS] All multi-format "
        "pipeline tests passed"
    )


if __name__ == "__main__":

    main()
