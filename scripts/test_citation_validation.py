
import json

from copy import deepcopy
from pathlib import Path

from src.chunking_engine import hierarchical_chunking

from src.chunk_metadata import (
    propagate_document_metadata
)

from src.citation_tracker import (
    attach_citation_metadata,
    validate_citation_metadata,
    build_page_word_ranges,
    assign_pages_to_word_range
)


def load_test_document():

    data = json.loads(
        Path(
            "data/processed/processed_documents.json"
        ).read_text(encoding="utf-8")
    )

    return next(
        document
        for document in data["documents"]
        if document["document_id"] == "HR-201"
    )


def run_validation_test(
    test_id,
    test_name,
    document,
    original_result,
    expected_valid,
    mutation=None,
    expected_error=None
):

    result = deepcopy(original_result)

    if mutation is not None:
        mutation(result)

    report = validate_citation_metadata(
        document,
        result
    )

    actual_valid = report["validation_passed"]

    error_detected = (
        expected_error is None
        or any(
            expected_error in error
            for error in report["errors"]
        )
    )

    passed = (
        actual_valid == expected_valid
        and error_detected
    )

    print("-" * 60)

    print(f"Test ID: {test_id}")
    print(f"Test name: {test_name}")
    print(f"Expected valid: {expected_valid}")
    print(f"Actual valid: {actual_valid}")
    print(f"Detected errors: {report['total_errors']}")

    for error in report["errors"][:3]:
        print(f"  - {error}")

    print(
        f"Test status: "
        f"{'PASSED' if passed else 'FAILED'}"
    )

    return passed


def run_edge_case_test(
    test_id,
    test_name,
    test_function
):

    print("-" * 60)

    print(f"Test ID: {test_id}")
    print(f"Test name: {test_name}")

    try:

        test_function()

        print("Test status: PASSED")

        return True

    except Exception as error:

        print(f"Error: {error!r}")

        print("Test status: FAILED")

        return False


def check_page_assignment(
    start_word,
    end_word,
    page_ranges,
    expected_pages,
    expected_mapped_words,
    expected_spans
):

    result = assign_pages_to_word_range(
        start_word,
        end_word,
        page_ranges
    )

    assert result["page_numbers"] == expected_pages

    assert (
        result["mapped_word_count"]
        == expected_mapped_words
    )

    assert (
        result["page_count"]
        == len(expected_pages)
    )

    assert [
        span["word_count"]
        for span in result["page_spans"]
    ] == expected_spans

    print("Source pages:", result["page_numbers"])

    print(
        "Mapped words:",
        result["mapped_word_count"]
    )

    return result


def expect_value_error(
    start_word,
    end_word,
    page_ranges
):

    try:

        assign_pages_to_word_range(
            start_word,
            end_word,
            page_ranges
        )

    except ValueError as error:

        print("Expected error detected:", error)

        return

    raise AssertionError(
        "Expected ValueError was not raised"
    )


def main():

    document = load_test_document()

    result = hierarchical_chunking(
        document["text"],
        document["document_id"]
    )

    enriched = propagate_document_metadata(
        document,
        result
    )

    cited = attach_citation_metadata(
        document,
        enriched
    )

    pages = build_page_word_ranges(document)

    print("=" * 60)

    print(
        "KNOWBRIDGE AI - CITATION VALIDATION TESTING"
    )

    print("=" * 60)

    results = []

    # Positive and negative validation tests

    test_cases = [

        (
            "TC01",
            "Valid citations",
            True,
            None,
            None
        ),

        (
            "TC02",
            "Missing parent citation",
            False,
            lambda r: r["parents"][0].pop("citation"),
            "Missing citation"
        ),

        (
            "TC03",
            "Missing child citation",
            False,
            lambda r: r["children"][0].pop("citation"),
            "Missing citation"
        ),

        (
            "TC04",
            "Incorrect document ID",
            False,
            lambda r: r["children"][0]["citation"].update(
                document_id="INVALID-DOC"
            ),
            "Citation mismatch"
        ),

        (
            "TC05",
            "Incorrect source path",
            False,
            lambda r: r["children"][0]["citation"].update(
                source="finance/invalid.pdf"
            ),
            "Citation mismatch"
        ),

        (
            "TC06",
            "Incorrect version",
            False,
            lambda r: r["children"][0]["citation"].update(
                version="99.0"
            ),
            "Citation mismatch"
        ),

        (
            "TC07",
            "Incorrect document title",
            False,
            lambda r: r["children"][0]["citation"].update(
                document_title="Incorrect Title"
            ),
            "Citation mismatch"
        ),

        (
            "TC08",
            "Incorrect page number",
            False,
            lambda r: r["children"][0]["citation"].update(
                page_numbers=[99]
            ),
            "Invalid page references"
        ),

        (
            "TC09",
            "Empty page reference",
            False,
            lambda r: r["children"][0]["citation"].update(
                page_numbers=[7]
            ),
            "Invalid page references"
        ),

        (
            "TC10",
            "Incorrect start offset",
            False,
            lambda r: r["children"][0]["citation"].update(
                start_word=-1
            ),
            "Invalid word range"
        ),

        (
            "TC11",
            "Incorrect end offset",
            False,
            lambda r: r["children"][0]["citation"].update(
                end_word=9999
            ),
            "Invalid word range"
        ),

        (
            "TC12",
            "Incorrect word count",
            False,
            lambda r: r["children"][0]["citation"].update(
                word_count=999
            ),
            "Invalid word range"
        ),

        (
            "TC13",
            "Incorrect parent reference",
            False,
            lambda r: r["children"][0]["citation"].update(
                parent_id="HR-201-P999"
            ),
            "Parent-child citation mismatch"
        ),

        (
            "TC14",
            "Incorrect page span",
            False,
            lambda r: (
                r["children"][0]["citation"]
                ["page_spans"][0].update(
                    word_count=999
                )
            ),
            "Citation mismatch"
        ),

        (
            "TC15",
            "Incorrect citation type",
            False,
            lambda r: r["children"][0]["citation"].update(
                citation_type="document_level"
            ),
            "Citation mismatch"
        ),

        (
            "TC16",
            "Incorrect statistics",
            False,
            lambda r: r["citation_statistics"].update(
                total_children=999
            ),
            "Citation statistics mismatch"
        ),

        (
            "TC17",
            "Incorrect page range mapping",
            False,
            lambda r: r["page_ranges"][0].update(
                end_word=999
            ),
            "Page range mapping mismatch"
        )
    ]

    for (
        test_id,
        test_name,
        expected_valid,
        mutation,
        expected_error
    ) in test_cases:

        passed = run_validation_test(
            test_id,
            test_name,
            document,
            cited,
            expected_valid,
            mutation,
            expected_error
        )

        results.append(passed)

    # Algorithm edge cases

    def test_document_without_pages():

        result = check_page_assignment(
            0, 20, [], [], 0, []
        )

        assert (
            result["citation_type"]
            == "document_level"
        )

        assert result["start_page"] is None

        assert result["end_page"] is None


    def test_empty_intermediate_page():

        synthetic_document = {
            "document_id": "TEST-EMPTY-PAGE",

            "text": "alpha beta gamma delta",

            "pages": [
                {
                    "page_number": 1,
                    "text": "alpha beta",
                    "word_count": 2
                },
                {
                    "page_number": 2,
                    "text": "",
                    "word_count": 0
                },
                {
                    "page_number": 3,
                    "text": "gamma delta",
                    "word_count": 2
                }
            ]
        }

        synthetic_pages = build_page_word_ranges(
            synthetic_document
        )

        check_page_assignment(
            1,
            3,
            synthetic_pages,
            [1, 3],
            2,
            [1, 1]
        )


    edge_cases = [

        (
            "TC18",
            "Exact page boundary",
            lambda: check_page_assignment(
                98, 232, pages, [2], 134, [134]
            )
        ),

        (
            "TC19",
            "Multiple page overlap",
            lambda: check_page_assignment(
                210, 296, pages,
                [2, 3], 86, [22, 64]
            )
        ),

        (
            "TC20",
            "Final document word",
            lambda: check_page_assignment(
                831, 832, pages, [6], 1, [1]
            )
        ),

        (
            "TC21",
            "Document without pages",
            test_document_without_pages
        ),

        (
            "TC22",
            "Empty intermediate page",
            test_empty_intermediate_page
        ),

        (
            "TC23",
            "Invalid negative offset",
            lambda: expect_value_error(
                -1, 20, pages
            )
        ),

        (
            "TC24",
            "Zero-length range",
            lambda: expect_value_error(
                20, 20, pages
            )
        ),

        (
            "TC25",
            "Out-of-bound range",
            lambda: expect_value_error(
                800, 900, pages
            )
        )
    ]

    for test_id, test_name, test_function in edge_cases:

        passed = run_edge_case_test(
            test_id,
            test_name,
            test_function
        )

        results.append(passed)

    total_tests = len(results)

    passed_tests = sum(results)

    failed_tests = total_tests - passed_tests

    success_rate = (
        passed_tests / total_tests * 100
    )

    print("=" * 60)

    print("CITATION TESTING SUMMARY")

    print("=" * 60)

    print("Total tests:", total_tests)

    print("Passed tests:", passed_tests)

    print("Failed tests:", failed_tests)

    print(f"Success rate: {success_rate:.2f}%")

    assert failed_tests == 0, (
        "Some citation tests failed"
    )

    print(
        "[SUCCESS] All citation validation "
        "and edge case tests passed"
    )


if __name__ == "__main__":

    main()
