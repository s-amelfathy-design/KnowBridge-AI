
from pathlib import Path
import json

from src.document_loader import (
    DATA_DIR,
    load_document,
    load_pdf_pages
)

from src.metadata_extractor import extract_metadata
from src.text_processor import clean_text


SUPPORTED_FORMATS = {".pdf", ".docx", ".txt"}


def process_document(file_path: Path) -> dict:
    """Process a document and preserve its source metadata."""

    file_path = Path(file_path)

    if not file_path.is_file():
        raise FileNotFoundError(file_path)

    if file_path.suffix.lower() not in SUPPORTED_FORMATS:
        raise ValueError(
            f"Unsupported file format: {file_path.suffix}"
        )

    # Extract original text
    original_text = load_document(file_path)

    # Extract document metadata
    metadata = extract_metadata(file_path)

    # Clean document text
    cleaned_text = clean_text(original_text)

    if not cleaned_text:
        raise ValueError(
            f"Empty document after cleaning: {file_path}"
        )

    # Preserve PDF page-level information
    pages = []

    if file_path.suffix.lower() == ".pdf":

        for page in load_pdf_pages(file_path):

            page_text = clean_text(page["text"])

            pages.append({
                "page_number": page["page_number"],
                "text": page_text,
                "word_count": len(page_text.split()),
                "character_count": len(page_text)
            })

    processed_document = {
        "document_id": metadata["document_id"],
        "source": file_path.relative_to(DATA_DIR).as_posix(),
        "metadata": metadata,
        "text": cleaned_text,
        "pages": pages,
        "statistics": {
            "original_character_count": len(original_text),
            "cleaned_character_count": len(cleaned_text),
            "word_count": len(cleaned_text.split()),
            "page_count": len(pages) if pages else None
        }
    }

    return processed_document



def process_all_documents() -> list:
    """Process all supported documents in the dataset."""

    files = sorted(
        path for path in DATA_DIR.rglob("*")
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_FORMATS
    )

    processed_documents = []
    errors = []

    for file_path in files:

        try:
            document = process_document(file_path)

            processed_documents.append(document)

        except Exception as error:

            errors.append({
                "source": file_path.relative_to(
                    DATA_DIR
                ).as_posix(),
                "error": str(error)
            })

    total_words = sum(
        doc["statistics"]["word_count"]
        for doc in processed_documents
    )

    total_pages = sum(
        len(doc["pages"])
        for doc in processed_documents
    )

    empty_pages = sum(
        not page["text"].strip()
        for doc in processed_documents
        for page in doc["pages"]
    )

    unique_ids = {
        doc["document_id"]
        for doc in processed_documents
    }

    print("=" * 60)
    print("KNOWBRIDGE AI - DOCUMENT PROCESSING REPORT")
    print("=" * 60)

    print(f"Total documents: {len(files)}")
    print(f"Successfully processed: {len(processed_documents)}")
    print(f"Failed documents: {len(errors)}")
    print(f"Unique document IDs: {len(unique_ids)}")
    print(f"Total cleaned words: {total_words}")
    print(f"Total PDF pages: {total_pages}")
    print(f"Empty PDF pages after cleaning: {empty_pages}")

    if errors:

        print("\nPROCESSING ERRORS")

        for error in errors:
            print(
                f"[ERROR] {error['source']}: "
                f"{error['error']}"
            )

        raise RuntimeError(
            "Document processing failed for one or more files"
        )

    if len(unique_ids) != len(processed_documents):
        raise ValueError("Duplicate document IDs detected")

    if len(processed_documents) != len(files):
        raise ValueError("Document count mismatch")

    print("\n[SUCCESS] All documents processed successfully")
    print("=" * 60)

    return processed_documents


def save_processed_documents(documents: list) -> Path:
    """Save processed documents for downstream RAG stages."""

    output_dir = DATA_DIR.parent / "processed"

    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path = output_dir / "processed_documents.json"

    payload = {
        "company": "NovaTech Solutions",
        "dataset_version": "2.1",
        "total_documents": len(documents),
        "total_words": sum(
            doc["statistics"]["word_count"]
            for doc in documents
        ),
        "documents": documents
    }

    with output_path.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            payload,
            file,
            indent=2,
            ensure_ascii=False
        )

    print("=" * 60)
    print("PROCESSED DOCUMENTS SAVED")
    print("=" * 60)

    print(f"Output file: {output_path}")
    print(f"Total documents: {len(documents)}")

    print(
        f"File size: "
        f"{output_path.stat().st_size / 1024:.2f} KB"
    )

    print("[SUCCESS] Processed documents saved successfully")

    return output_path


if __name__ == "__main__":
    documents = process_all_documents()
    save_processed_documents(documents)
