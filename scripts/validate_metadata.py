
from collections import Counter
from src.metadata_extractor import (
    extract_metadata,
    DATA_DIR
)


SUPPORTED_FORMATS = {".pdf", ".docx", ".txt"}

REQUIRED_FIELDS = [
    "document_id",
    "title",
    "department",
    "version",
    "effective_date",
    "access_level"
]

VERSIONING_FIELDS = [
    "policy_id",
    "document_type",
    "status",
    "document_owner"
]


def validate_metadata():

    files = sorted(
        path for path in DATA_DIR.rglob("*")
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_FORMATS
    )

    documents = []
    errors = []
    missing_fields = Counter()
    status_counts = Counter()
    version_counts = Counter()
    access_counts = Counter()

    for file_path in files:

        try:
            metadata = extract_metadata(file_path)
            documents.append(metadata)

            for field in REQUIRED_FIELDS:

                if not metadata.get(field):
                    errors.append(
                        f"{metadata['file_path']}: "
                        f"Missing required field {field}"
                    )

            for field in VERSIONING_FIELDS:

                if not metadata.get(field):
                    missing_fields[field] += 1

            status = metadata.get("status") or "Unspecified"
            version = metadata.get("version") or "Unknown"
            access = metadata.get("access_level") or "Unknown"

            status_counts[status] += 1
            version_counts[version] += 1
            access_counts[access] += 1

            if status == "Archived":

                if not metadata.get("expiry_date"):
                    errors.append(
                        f"{metadata['file_path']}: "
                        "Archived document has no expiry date"
                    )

            if status == "Active":

                if metadata.get("expiry_date"):
                    errors.append(
                        f"{metadata['file_path']}: "
                        "Active document has an expiry date"
                    )

        except Exception as error:
            errors.append(f"{file_path}: {error}")

    # Check unique document IDs
    document_ids = Counter(
        document["document_id"]
        for document in documents
        if document.get("document_id")
    )

    duplicate_ids = {
        document_id: count
        for document_id, count in document_ids.items()
        if count > 1
    }

    # Check historical policies
    archived_documents = [
        document for document in documents
        if document.get("status") == "Archived"
    ]

    for archived in archived_documents:

        matching_active = [
            document for document in documents
            if document.get("policy_id") == archived.get("policy_id")
            and document.get("status") == "Active"
            and document.get("document_type") == "Policy"
            and document.get("version") != archived.get("version")
        ]

        if not archived.get("policy_id") or not matching_active:
            errors.append(
                f"{archived['document_id']}: "
                "No matching active policy"
            )

    print("=" * 60)
    print("KNOWBRIDGE AI - METADATA QUALITY REPORT")
    print("=" * 60)

    print(f"Total documents: {len(files)}")
    print(f"Metadata extracted: {len(documents)}")
    print(f"Unique document IDs: {len(document_ids)}")
    print(f"Duplicate document IDs: {len(duplicate_ids)}")
    print(f"Validation errors: {len(errors)}")

    print("\nMISSING VERSIONING FIELDS")

    for field in VERSIONING_FIELDS:
        print(f"{field}: {missing_fields[field]}")

    print("\nDOCUMENT STATUS DISTRIBUTION")

    for status, count in status_counts.items():
        print(f"{status}: {count}")

    print("\nVERSION DISTRIBUTION")

    for version, count in version_counts.items():
        print(f"{version}: {count}")

    print("\nACCESS LEVEL DISTRIBUTION")

    for access, count in access_counts.items():
        print(f"{access}: {count}")

    print("\nHISTORICAL POLICIES")

    for document in archived_documents:
        print(
            f"{document['document_id']} | "
            f"{document['policy_id']} | "
            f"Version {document['version']}"
        )

    print("\nVALIDATION ISSUES")

    for error in errors:
        print(f"[ERROR] {error}")

    for document_id, count in duplicate_ids.items():
        print(f"[DUPLICATE ID] {document_id}: {count}")

    if not errors and not duplicate_ids:
        print("\n[SUCCESS] Metadata validation passed")
    else:
        print("\n[WARNING] Metadata issues detected")

    print("=" * 60)

    return not errors and not duplicate_ids


if __name__ == "__main__":
    raise SystemExit(
        0 if validate_metadata() else 1
    )
