
import json

from copy import deepcopy
from pathlib import Path

from src.chunking_engine import hierarchical_chunking

from src.chunk_metadata import (
    propagate_document_metadata,
    validate_chunk_metadata
)


BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_FILE = (
    BASE_DIR
    / "data"
    / "processed"
    / "processed_documents.json"
)


def run_metadata_tests():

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

    original = propagate_document_metadata(
        document,
        result
    )

    results = []

    print("=" * 60)
    print("KNOWBRIDGE AI - METADATA NEGATIVE TESTING")
    print("=" * 60)

    def run_test(
        test_id,
        test_name,
        test_data,
        expected_valid,
        expected_error=None
    ):

        report = validate_chunk_metadata(
            document,
            test_data
        )

        passed = (
            report["validation_passed"]
            == expected_valid
        )

        if expected_error is not None:

            error_detected = any(
                expected_error in error
                for error in report["errors"]
            )

            passed = passed and error_detected

        results.append(passed)

        print("\n" + "-" * 60)
        print("Test ID:", test_id)
        print("Test name:", test_name)
        print("Expected valid:", expected_valid)
        print("Actual valid:", report["validation_passed"])
        print("Detected errors:", report["total_errors"])

        for error in report["errors"]:
            print("  -", error)

        print(
            "Test status:",
            "PASSED" if passed else "FAILED"
        )

    # TC01: Valid metadata
    run_test(
        "TC01",
        "Valid metadata",
        deepcopy(original),
        True
    )

    # TC02: Missing child metadata
    test_data = deepcopy(original)
    del test_data["children"][0]["metadata"]

    run_test(
        "TC02",
        "Missing child metadata",
        test_data,
        False,
        "Missing metadata"
    )

    # TC03: Missing parent metadata
    test_data = deepcopy(original)
    del test_data["parents"][0]["metadata"]

    run_test(
        "TC03",
        "Missing parent metadata",
        test_data,
        False,
        "Missing metadata"
    )

    # TC04: Missing metadata field
    test_data = deepcopy(original)
    del test_data["children"][0]["metadata"]["title"]

    run_test(
        "TC04",
        "Missing metadata field",
        test_data,
        False,
        "Missing fields"
    )

    # TC05: Incorrect department
    test_data = deepcopy(original)

    test_data["children"][0]["metadata"][
        "department"
    ] = "finance"

    run_test(
        "TC05",
        "Incorrect department",
        test_data,
        False,
        "Metadata mismatch"
    )

    # TC06: Unauthorized access level change
    test_data = deepcopy(original)

    test_data["children"][0]["metadata"][
        "access_level"
    ] = "All Employees"

    run_test(
        "TC06",
        "Unauthorized access level change",
        test_data,
        False,
        "Access level mismatch"
    )

    # TC07: Incorrect document ID
    test_data = deepcopy(original)

    test_data["children"][0][
        "document_id"
    ] = "INVALID-DOC"

    run_test(
        "TC07",
        "Incorrect document ID",
        test_data,
        False,
        "Document ID mismatch"
    )

    # TC08: Incorrect document version
    test_data = deepcopy(original)

    test_data["children"][0]["metadata"][
        "version"
    ] = "99.0"

    run_test(
        "TC08",
        "Incorrect document version",
        test_data,
        False,
        "Metadata mismatch"
    )

    # TC09: Incorrect document status
    test_data = deepcopy(original)

    test_data["children"][0]["metadata"][
        "status"
    ] = "Archived"

    run_test(
        "TC09",
        "Incorrect document status",
        test_data,
        False,
        "Metadata mismatch"
    )

    # TC10: Incorrect source path
    test_data = deepcopy(original)

    test_data["children"][0]["metadata"][
        "source"
    ] = "finance/invalid_document.pdf"

    run_test(
        "TC10",
        "Incorrect source path",
        test_data,
        False,
        "Metadata mismatch"
    )

    # TC11: Parent-child metadata mismatch
    test_data = deepcopy(original)

    test_data["parents"][0]["metadata"][
        "document_owner"
    ] = "Incorrect Owner"

    run_test(
        "TC11",
        "Parent-child metadata mismatch",
        test_data,
        False,
        "Parent-child metadata mismatch"
    )

    # TC12: Incorrect document-level metadata
    test_data = deepcopy(original)

    test_data["document_metadata"][
        "title"
    ] = "Incorrect Title"

    run_test(
        "TC12",
        "Incorrect document-level metadata",
        test_data,
        False,
        "Document-level metadata mismatch"
    )

    # TC13: Missing parent reference
    test_data = deepcopy(original)

    test_data["children"][0][
        "parent_id"
    ] = "HR-201-P999"

    run_test(
        "TC13",
        "Missing parent reference",
        test_data,
        False,
        "Parent not found"
    )

    # TC14: Incorrect effective date
    test_data = deepcopy(original)

    test_data["children"][0]["metadata"][
        "effective_date"
    ] = "January 1, 2030"

    run_test(
        "TC14",
        "Incorrect effective date",
        test_data,
        False,
        "Metadata mismatch"
    )

    # TC15: Incorrect expiry date
    test_data = deepcopy(original)

    test_data["children"][0]["metadata"][
        "expiry_date"
    ] = "December 31, 2025"

    run_test(
        "TC15",
        "Incorrect expiry date",
        test_data,
        False,
        "Metadata mismatch"
    )

    # Final summary
    total_tests = len(results)
    passed_tests = sum(results)
    failed_tests = total_tests - passed_tests

    print("\n" + "=" * 60)
    print("METADATA TESTING SUMMARY")
    print("=" * 60)

    print("Total tests:", total_tests)
    print("Passed tests:", passed_tests)
    print("Failed tests:", failed_tests)

    print(
        "Success rate:",
        f"{passed_tests / total_tests * 100:.2f}%"
    )

    assert failed_tests == 0, (
        "One or more metadata tests failed"
    )

    print("\n[SUCCESS] All metadata validation tests passed")


if __name__ == "__main__":
    run_metadata_tests()
