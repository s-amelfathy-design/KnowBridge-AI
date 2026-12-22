
import json

from pathlib import Path
from collections import Counter, defaultdict
from statistics import mean, median
from pprint import pprint

from src.dataset_chunk_validator import (
    validate_chunked_dataset
)


DATA_DIRECTORY = Path("data/processed")


def load_json(file_name):

    path = DATA_DIRECTORY / file_name

    if not path.exists():
        raise FileNotFoundError(
            f"File not found: {path}"
        )

    return json.loads(
        path.read_text(encoding="utf-8")
    )


def validate_saved_files(
    original_data,
    parent_data,
    child_data,
    complete_data,
    report_data
):

    # Validate shared dataset information

    shared_fields = [
        "project",
        "company",
        "schema_version",
        "dataset_version",
        "created_at",
        "chunking_strategy",
        "configuration",
        "total_documents"
    ]

    for field in shared_fields:

        values = [
            payload[field]
            for payload in [
                parent_data,
                child_data,
                complete_data,
                report_data
            ]
        ]

        assert all(
            value == values[0]
            for value in values
        ), f"Shared field mismatch: {field}"

    assert (
        original_data["dataset_version"]
        == complete_data["dataset_version"]
    ), "Dataset version mismatch"

    # Validate separate chunk files

    expected_parents = [
        parent
        for document in complete_data["documents"]
        for parent in document["parents"]
    ]

    expected_children = [
        child
        for document in complete_data["documents"]
        for child in document["children"]
    ]

    assert (
        parent_data["chunks"] == expected_parents
    ), "Parent file content mismatch"

    assert (
        child_data["chunks"] == expected_children
    ), "Child file content mismatch"

    assert parent_data["chunk_level"] == "parent"

    assert child_data["chunk_level"] == "child"

    assert (
        parent_data["total_chunks"]
        == len(expected_parents)
    )

    assert (
        child_data["total_chunks"]
        == len(expected_children)
    )

    assert parent_data["total_words"] == sum(
        chunk["word_count"]
        for chunk in expected_parents
    )

    assert child_data["total_words"] == sum(
        chunk["word_count"]
        for chunk in expected_children
    )

    # Validate stored reports

    assert (
        report_data["dataset_statistics"]
        == complete_data["dataset_statistics"]
    )

    assert (
        report_data["global_validation"]
        == complete_data["global_validation"]
    )

    assert report_data["document_statistics"] == [
        document["pipeline_statistics"]
        for document in complete_data["documents"]
    ]

    # Revalidate persisted dataset

    validation_report = validate_chunked_dataset(
        original_data["documents"],
        complete_data
    )

    assert validation_report["validation_passed"], (
        validation_report["errors"]
    )

    assert (
        validation_report
        == complete_data["global_validation"]
    ), "Stored validation report mismatch"

    return {
        "shared_metadata_consistent": True,
        "parent_file_matches_snapshot": True,
        "child_file_matches_snapshot": True,
        "statistics_consistent": True,
        "global_validation_passed": True,
        "total_errors": 0,
        "validation_passed": True
    }


def calculate_size_statistics(chunks):

    sizes = [
        chunk["word_count"]
        for chunk in chunks
    ]

    return {
        "total_chunks": len(chunks),

        "total_words": sum(sizes),

        "minimum_size": min(sizes),

        "maximum_size": max(sizes),

        "average_size": round(
            mean(sizes), 2
        ),

        "median_size": median(sizes)
    }


def calculate_size_distribution(chunks):

    distribution = {
        "1-9 words": 0,
        "10-19 words": 0,
        "20-39 words": 0,
        "40-59 words": 0,
        "60-79 words": 0,
        "80-100 words": 0,
        "Above 100 words": 0
    }

    for chunk in chunks:

        size = chunk["word_count"]

        if size < 10:
            distribution["1-9 words"] += 1

        elif size < 20:
            distribution["10-19 words"] += 1

        elif size < 40:
            distribution["20-39 words"] += 1

        elif size < 60:
            distribution["40-59 words"] += 1

        elif size < 80:
            distribution["60-79 words"] += 1

        elif size <= 100:
            distribution["80-100 words"] += 1

        else:
            distribution["Above 100 words"] += 1

    return distribution


def calculate_department_statistics(
    parents,
    children
):

    department_stats = defaultdict(
        lambda: {
            "parents": 0,
            "children": 0,
            "parent_words": 0,
            "child_words": 0
        }
    )

    for parent in parents:

        department = (
            parent["metadata"].get("department")
            or "unknown"
        )

        department_stats[department]["parents"] += 1

        department_stats[department]["parent_words"] += (
            parent["word_count"]
        )

    for child in children:

        department = (
            child["metadata"].get("department")
            or "unknown"
        )

        department_stats[department]["children"] += 1

        department_stats[department]["child_words"] += (
            child["word_count"]
        )

    for department, stats in department_stats.items():

        stats["total_chunks"] = (
            stats["parents"]
            + stats["children"]
        )

        stats["average_child_size"] = (
            round(
                stats["child_words"]
                / stats["children"],
                2
            )
            if stats["children"]
            else 0
        )

    return dict(
        sorted(department_stats.items())
    )


def main():

    print("=" * 60)

    print("KNOWBRIDGE AI - CHUNKING ANALYTICS")

    print("=" * 60)

    # Load saved files directly

    original_data = load_json(
        "processed_documents.json"
    )

    parent_data = load_json(
        "parent_chunks.json"
    )

    child_data = load_json(
        "child_chunks.json"
    )

    complete_data = load_json(
        "chunked_dataset.json"
    )

    report_data = load_json(
        "chunking_report.json"
    )

    print("[SUCCESS] All dataset files loaded")

    # Validate persisted files

    storage_validation = validate_saved_files(
        original_data,
        parent_data,
        child_data,
        complete_data,
        report_data
    )

    print("\nSTORAGE VALIDATION")

    pprint(storage_validation)

    parents = parent_data["chunks"]

    children = child_data["chunks"]

    # Parent size analytics

    print("\nPARENT CHUNK STATISTICS")

    pprint(
        calculate_size_statistics(parents)
    )

    # Child size analytics

    print("\nCHILD CHUNK STATISTICS")

    pprint(
        calculate_size_statistics(children)
    )

    # Child size distribution

    print("\nCHILD SIZE DISTRIBUTION")

    size_distribution = (
        calculate_size_distribution(children)
    )

    for category, count in size_distribution.items():

        percentage = (
            count / len(children) * 100
        )

        print(
            f"{category}: "
            f"{count} ({percentage:.2f}%)"
        )

    # Hierarchical distribution

    children_per_parent = Counter(
        child["parent_id"]
        for child in children
    )

    print("\nHIERARCHICAL STATISTICS")

    pprint({

        "total_parents": len(parents),

        "total_children": len(children),

        "average_children_per_parent": round(
            len(children) / len(parents),
            2
        ),

        "minimum_children_per_parent": min(
            children_per_parent.values()
        ),

        "maximum_children_per_parent": max(
            children_per_parent.values()
        ),

        "parents_with_single_child": sum(
            count == 1
            for count in children_per_parent.values()
        )
    })

    # Department analytics

    print("\nDEPARTMENT CHUNK STATISTICS")

    department_statistics = (
        calculate_department_statistics(
            parents,
            children
        )
    )

    pprint(department_statistics)

    # Access level and document status

    print("\nCHILD ACCESS LEVEL DISTRIBUTION")

    pprint(dict(Counter(
        child["metadata"].get("access_level")
        or "Unspecified"
        for child in children
    )))

    print("\nCHILD DOCUMENT STATUS DISTRIBUTION")

    pprint(dict(Counter(
        child["metadata"].get("status")
        or "Unspecified"
        for child in children
    )))

    # Citation analytics

    print("\nCITATION DISTRIBUTION")

    pprint(dict(Counter(
        chunk["citation"]["citation_type"]
        for chunk in parents + children
    )))

    # Identify potential chunking quality issues

    min_child_size = complete_data[
        "configuration"
    ]["min_child_size"]

    max_child_size = complete_data[
        "configuration"
    ]["max_child_size"]

    small_children = [
        child
        for child in children
        if child["word_count"] < min_child_size
    ]

    oversized_children = [
        child
        for child in children
        if child["word_count"] > max_child_size
    ]

    print("\nCHUNKING QUALITY INDICATORS")

    pprint({

        "configured_minimum_words": min_child_size,

        "configured_maximum_words": max_child_size,

        "children_below_minimum": len(
            small_children
        ),

        "children_below_minimum_percentage": round(
            len(small_children)
            / len(children) * 100,
            2
        ),

        "oversized_children": len(
            oversized_children
        )
    })

    assert not oversized_children

    assert sum(
        size_distribution.values()
    ) == len(children)

    print("=" * 60)

    print(
        "[SUCCESS] Saved dataset verified "
        "and analytics completed"
    )

    print("=" * 60)


if __name__ == "__main__":

    main()
