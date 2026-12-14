
from scripts.long_document_content import (
    LONG_DOCUMENT_CONFIG,
    build_long_document_content
)

from scripts.generate_dataset import (
    DATA_DIR,
    save_pdf,
    save_docx
)


def generate_long_documents(dry_run=True):
    """Generate department-level enterprise handbooks."""

    planned_documents = []

    for index, (department, config) in enumerate(
        LONG_DOCUMENT_CONFIG.items()
    ):

        content = build_long_document_content(department)

        word_count = len(content.split())

        if word_count < 500:
            raise ValueError(
                f"Document is too short: {department}"
            )

        extension = ".pdf" if index % 2 == 0 else ".docx"

        file_name = (
            config["title"]
            .lower()
            .replace(" ", "_")
            .replace("-", "_")
            + extension
        )

        file_path = DATA_DIR / department / file_name

        if file_path.exists():
            raise FileExistsError(
                f"Document already exists: {file_path}"
            )

        planned_documents.append(
            (file_path, content, extension, word_count)
        )

    unique_paths = {
        item[0] for item in planned_documents
    }

    if len(unique_paths) != len(planned_documents):
        raise ValueError("Duplicate file paths detected")

    print("=" * 60)
    print("LONG DOCUMENT GENERATION")
    print(f"Dry run: {dry_run}")
    print("=" * 60)

    for file_path, content, extension, word_count in planned_documents:

        if not dry_run:

            if extension == ".pdf":
                save_pdf(content, file_path)

            elif extension == ".docx":
                save_docx(content, file_path)

        status = "PLANNED" if dry_run else "CREATED"

        print(
            f"[{status}] "
            f"{file_path.relative_to(DATA_DIR).as_posix()} "
            f"| {word_count} words"
        )

    print("=" * 60)
    print(f"Total long documents: {len(planned_documents)}")

    print(
        "Total words:",
        sum(item[3] for item in planned_documents)
    )

    print(
        "PDF documents:",
        sum(item[2] == ".pdf" for item in planned_documents)
    )

    print(
        "DOCX documents:",
        sum(item[2] == ".docx" for item in planned_documents)
    )

    print("[SUCCESS] Long document generation completed")


if __name__ == "__main__":
    generate_long_documents(dry_run=True)
