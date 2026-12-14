
import re
import json
from src.document_loader import DATA_DIR, load_document


def extract_field(text, field_name):
    """Extract a metadata field from document text."""

    pattern = rf"^\s*{re.escape(field_name)}\s*:\s*([^\r\n]+)"

    match = re.search(
        pattern,
        text,
        re.IGNORECASE | re.MULTILINE
    )

    return match.group(1).strip() if match else None



def extract_metadata(file_path):
    """Extract metadata from a single document."""

    text = load_document(file_path)

    metadata = {
        "document_id": extract_field(text, "Document ID"),
        "policy_id": extract_field(text, "Policy ID"),
        "title": file_path.stem.replace("_", " ").title(),
        "department": file_path.parent.name,
        "document_type": extract_field(text, "Document Type"),
        "file_name": file_path.name,
        "file_type": file_path.suffix.lower().lstrip("."),
        "file_path": file_path.relative_to(DATA_DIR).as_posix(),
        "version": extract_field(text, "Version"),
        "status": extract_field(text, "Status"),
        "effective_date": extract_field(text, "Effective Date"),
        "expiry_date": extract_field(text, "Expiry Date"),
        "access_level": extract_field(text, "Access Level"),
        "document_owner": extract_field(text, "Document Owner"),
        "character_count": len(text)
    }

    if metadata["expiry_date"] == "None":
        metadata["expiry_date"] = None

    return metadata



def generate_metadata():
    """Generate metadata for all dataset documents."""

    supported_extensions = {".pdf", ".docx", ".txt"}

    files = sorted(
        file_path
        for file_path in DATA_DIR.rglob("*")
        if file_path.is_file()
        and file_path.suffix.lower() in supported_extensions
    )

    documents = []

    for file_path in files:
        metadata = extract_metadata(file_path)
        documents.append(metadata)

        print(f"[SUCCESS] {file_path.name}")

    dataset_metadata = {
        "company": "NovaTech Solutions",
        "dataset_version": "2.1",
        "synthetic": True,
        "total_documents": len(documents),
        "documents": documents
    }

    output_path = DATA_DIR.parent / "metadata.json"

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(
            dataset_metadata,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("=" * 60)
    print(f"Total documents processed: {len(documents)}")
    print(f"Metadata saved to: {output_path}")


if __name__ == "__main__":
    generate_metadata()

