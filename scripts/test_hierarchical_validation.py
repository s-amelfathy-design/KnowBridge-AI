
import json

from copy import deepcopy
from pathlib import Path

from src.chunking_engine import (
    build_parent_chunks,
    build_child_chunks,
    validate_parent_child_relationships
)


BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_FILE = (
    BASE_DIR
    / "data"
    / "processed"
    / "processed_documents.json"
)


def run_negative_tests():

    with PROCESSED_FILE.open(
        "r",
        encoding="utf-8"
    ) as file:
        data = json.load(file)

    document = next(
        doc for doc in data["documents"]
        if doc["document_id"] == "HR-201"
    )

    original_parents = build_parent_chunks(
        document["text"],
        document["document_id"]
    )

    original_children = build_child_chunks(
        original_parents
    )

    print("=" * 60)
    print("KNOWBRIDGE AI - HIERARCHICAL NEGATIVE TESTING")
    print("=" * 60)

    results = []

    def run_test(
        test_id,
        test_name,
        parents,
        children,
        expected_valid,
        expected_error=None
    ):

        report = validate_parent_child_relationships(
            parents,
            children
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

    # TC01: Valid data
    run_test(
        "TC01",
        "Valid parent-child relationships",
        deepcopy(original_parents),
        deepcopy(original_children),
        True
    )

    # TC02: Duplicate parent ID
    parents = deepcopy(original_parents)
    children = deepcopy(original_children)

    parents.append(deepcopy(parents[0]))

    run_test(
        "TC02",
        "Duplicate parent ID",
        parents,
        children,
        False,
        "Duplicate parent IDs"
    )

    # TC03: Duplicate child ID
    parents = deepcopy(original_parents)
    children = deepcopy(original_children)

    children.append(deepcopy(children[0]))

    run_test(
        "TC03",
        "Duplicate child ID",
        parents,
        children,
        False,
        "Duplicate child IDs"
    )

    # TC04: Orphan child
    parents = deepcopy(original_parents)
    children = deepcopy(original_children)

    children[0]["parent_id"] = "HR-201-P999"

    run_test(
        "TC04",
        "Orphan child",
        parents,
        children,
        False,
        "Orphan child"
    )

    # TC05: Parent without children
    parents = deepcopy(original_parents)
    children = deepcopy(original_children)

    target_parent_id = parents[0]["parent_id"]

    children = [
        child for child in children
        if child["parent_id"] != target_parent_id
    ]

    run_test(
        "TC05",
        "Parent without children",
        parents,
        children,
        False,
        "Parent without children"
    )

    # TC06: Modified child content
    parents = deepcopy(original_parents)
    children = deepcopy(original_children)

    children[0]["text"] += " Incorrect information."

    children[0]["word_count"] = len(
        children[0]["text"].split()
    )

    run_test(
        "TC06",
        "Modified child content",
        parents,
        children,
        False,
        "Content mismatch"
    )

    # TC07: Incorrect document ID
    parents = deepcopy(original_parents)
    children = deepcopy(original_children)

    children[0]["document_id"] = "INVALID-DOC"

    run_test(
        "TC07",
        "Incorrect document ID",
        parents,
        children,
        False,
        "Document mismatch"
    )

    # TC08: Incorrect parent heading
    parents = deepcopy(original_parents)
    children = deepcopy(original_children)

    children[0]["parent_heading"] = "Incorrect Topic"

    run_test(
        "TC08",
        "Incorrect parent heading",
        parents,
        children,
        False,
        "Parent heading mismatch"
    )

    # TC09: Invalid child size
    parents = deepcopy(original_parents)
    children = deepcopy(original_children)

    children[0]["text"] = " ".join(
        ["test"] * 101
    )

    children[0]["word_count"] = 101

    run_test(
        "TC09",
        "Maximum child size exceeded",
        parents,
        children,
        False,
        "Invalid child size"
    )

    # TC10: Invalid global index
    parents = deepcopy(original_parents)
    children = deepcopy(original_children)

    children[0]["chunk_index"] = 999

    run_test(
        "TC10",
        "Invalid global chunk index",
        parents,
        children,
        False,
        "Invalid global chunk indices"
    )

    # TC11: Incorrect section metadata
    parents = deepcopy(original_parents)
    children = deepcopy(original_children)

    children[0]["group_section_headings"] = [
        "Incorrect Section"
    ]

    run_test(
        "TC11",
        "Incorrect section metadata",
        parents,
        children,
        False,
        "Section metadata mismatch"
    )

    # TC12: Incorrect group index
    parents = deepcopy(original_parents)
    children = deepcopy(original_children)

    children[0]["group_index"] = 999

    run_test(
        "TC12",
        "Incorrect group index",
        parents,
        children,
        False,
        "Group index mismatch"
    )

    # TC13: Invalid child ID
    parents = deepcopy(original_parents)
    children = deepcopy(original_children)

    children[0]["child_id"] = "INVALID-CHILD"

    run_test(
        "TC13",
        "Invalid child ID",
        parents,
        children,
        False,
        "Invalid child ID"
    )

    # TC14: Incorrect child order
    parents = deepcopy(original_parents)
    children = deepcopy(original_children)

    children[0], children[1] = (
        children[1],
        children[0]
    )

    run_test(
        "TC14",
        "Incorrect child order",
        parents,
        children,
        False,
        "Invalid child order"
    )

    # Final test summary
    total_tests = len(results)
    passed_tests = sum(results)
    failed_tests = total_tests - passed_tests

    print("\n" + "=" * 60)
    print("NEGATIVE TESTING SUMMARY")
    print("=" * 60)

    print("Total tests:", total_tests)
    print("Passed tests:", passed_tests)
    print("Failed tests:", failed_tests)

    print(
        "Success rate:",
        f"{passed_tests / total_tests * 100:.2f}%"
    )

    assert failed_tests == 0, (
        "One or more validation tests failed"
    )

    print("\n[SUCCESS] All validation tests passed")


if __name__ == "__main__":
    run_negative_tests()
