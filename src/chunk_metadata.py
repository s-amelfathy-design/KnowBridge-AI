
from copy import deepcopy


DOCUMENT_METADATA_FIELDS = (
    "document_id",
    "policy_id",
    "title",
    "department",
    "document_type",
    "file_name",
    "file_type",
    "file_path",
    "version",
    "status",
    "effective_date",
    "expiry_date",
    "access_level",
    "document_owner"
)


def extract_chunk_metadata(
    document: dict
) -> dict:
    """Extract document metadata for chunk inheritance."""

    if not isinstance(document, dict):
        raise TypeError(
            "Document must be a dictionary"
        )

    document_id = document["document_id"]

    metadata = document["metadata"]

    if not isinstance(metadata, dict):
        raise TypeError(
            "Document metadata must be a dictionary"
        )

    if metadata.get("document_id") != document_id:

        raise ValueError(
            f"Document metadata ID mismatch: {document_id}"
        )

    chunk_metadata = {
        field: metadata.get(field)
        for field in DOCUMENT_METADATA_FIELDS
    }

    chunk_metadata["document_id"] = document_id

    chunk_metadata["source"] = document.get(
        "source"
    )

    return chunk_metadata


def propagate_document_metadata(
    document: dict,
    hierarchical_result: dict
) -> dict:
    """Attach document metadata to parent and child chunks."""

    if not isinstance(hierarchical_result, dict):
        raise TypeError(
            "Hierarchical result must be a dictionary"
        )

    if (
        document["document_id"]
        != hierarchical_result["document_id"]
    ):

        raise ValueError(
            "Document and hierarchical result ID mismatch"
        )

    metadata = extract_chunk_metadata(
        document
    )

    # Preserve the original hierarchical result
    enriched_result = deepcopy(
        hierarchical_result
    )

    # Add document-level metadata
    enriched_result["document_metadata"] = (
        deepcopy(metadata)
    )

    # Propagate metadata to parents and children
    for collection_name in ["parents", "children"]:

        for chunk in enriched_result[collection_name]:

            if (
                chunk["document_id"]
                != document["document_id"]
            ):

                raise ValueError(
                    f"Chunk document ID mismatch: "
                    f"{chunk['document_id']}"
                )

            chunk["metadata"] = deepcopy(
                metadata
            )

    return enriched_result



def validate_chunk_metadata(
    document: dict,
    hierarchical_result: dict
) -> dict:
    """Validate inherited metadata across hierarchical chunks."""

    expected_metadata = extract_chunk_metadata(
        document
    )

    errors = []

    required_fields = set(
        DOCUMENT_METADATA_FIELDS
    ) | {"source"}

    parents = hierarchical_result["parents"]
    children = hierarchical_result["children"]

    # Step 1: Validate document-level metadata
    if (
        hierarchical_result["document_id"]
        != document["document_id"]
    ):
        errors.append("Document ID mismatch")

    if (
        hierarchical_result.get("document_metadata")
        != expected_metadata
    ):
        errors.append(
            "Document-level metadata mismatch"
        )

    # Step 2: Build parent lookup
    parent_lookup = {
        parent["parent_id"]: parent
        for parent in parents
    }

    validated_parents = 0
    validated_children = 0

    missing_metadata_count = 0
    inconsistent_metadata_count = 0
    access_level_mismatches = 0

    # Step 3: Validate parent and child metadata
    for collection_name in ["parents", "children"]:

        for chunk in hierarchical_result[collection_name]:

            initial_error_count = len(errors)

            chunk_id = (
                chunk["parent_id"]
                if collection_name == "parents"
                else chunk["child_id"]
            )

            metadata = chunk.get("metadata")

            if not isinstance(metadata, dict):

                missing_metadata_count += 1

                errors.append(
                    f"Missing metadata: {chunk_id}"
                )

                continue

            # Validate required metadata fields
            missing_fields = (
                required_fields - set(metadata)
            )

            if missing_fields:

                errors.append(
                    f"Missing fields in {chunk_id}: "
                    f"{sorted(missing_fields)}"
                )

            # Validate document identification
            if (
                chunk.get("document_id")
                != document["document_id"]
            ):

                errors.append(
                    f"Document ID mismatch: {chunk_id}"
                )

            # Validate inherited metadata values
            if metadata != expected_metadata:

                inconsistent_metadata_count += 1

                errors.append(
                    f"Metadata mismatch: {chunk_id}"
                )

            # Validate access level separately
            if (
                metadata.get("access_level")
                != expected_metadata.get("access_level")
            ):

                access_level_mismatches += 1

                errors.append(
                    f"Access level mismatch: {chunk_id}"
                )

            # Step 4: Validate parent-child consistency
            if collection_name == "children":

                parent = parent_lookup.get(
                    chunk["parent_id"]
                )

                if parent is None:

                    errors.append(
                        f"Parent not found: {chunk_id}"
                    )

                elif parent.get("metadata") != metadata:

                    errors.append(
                        f"Parent-child metadata mismatch: "
                        f"{chunk_id}"
                    )

            # Count successfully validated chunks
            if len(errors) == initial_error_count:

                if collection_name == "parents":
                    validated_parents += 1
                else:
                    validated_children += 1

    # Step 5: Return validation report
    return {
        "total_parents": len(parents),
        "total_children": len(children),
        "validated_parents": validated_parents,
        "validated_children": validated_children,
        "missing_metadata_count": (
            missing_metadata_count
        ),
        "inconsistent_metadata_count": (
            inconsistent_metadata_count
        ),
        "access_level_mismatches": (
            access_level_mismatches
        ),
        "total_errors": len(errors),
        "validation_passed": len(errors) == 0,
        "errors": errors
    }
