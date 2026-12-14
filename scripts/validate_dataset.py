
from collections import Counter
from statistics import mean, median
from hashlib import sha256

from pypdf import PdfReader
from src.document_loader import DATA_DIR, load_document


SUPPORTED_FORMATS = {".pdf", ".docx", ".txt"}


def validate_dataset():

    files = sorted(
        path for path in DATA_DIR.rglob("*")
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_FORMATS
    )

    word_counts = []
    character_counts = []
    pdf_page_counts = []

    format_counts = Counter()
    department_counts = Counter()

    content_hashes = {}
    duplicate_documents = []
    short_documents = []
    empty_documents = []
    failed_documents = []

    for file_path in files:

        relative_path = file_path.relative_to(DATA_DIR).as_posix()

        format_counts[file_path.suffix.lower()] += 1
        department_counts[file_path.parent.name] += 1

        try:
            text = load_document(file_path).strip()

            if not text:
                empty_documents.append(relative_path)
                continue

            word_count = len(text.split())
            character_count = len(text)

            word_counts.append(word_count)
            character_counts.append(character_count)

            if word_count < 100:
                short_documents.append(
                    (relative_path, word_count)
                )

            content_hash = sha256(
                " ".join(text.split()).encode("utf-8")
            ).hexdigest()

            if content_hash in content_hashes:
                duplicate_documents.append(
                    (relative_path, content_hashes[content_hash])
                )
            else:
                content_hashes[content_hash] = relative_path

            if file_path.suffix.lower() == ".pdf":
                reader = PdfReader(file_path)
                pdf_page_counts.append(len(reader.pages))

        except Exception as error:
            failed_documents.append(
                (relative_path, str(error))
            )

    print("=" * 60)
    print("KNOWBRIDGE AI - DATASET QUALITY REPORT")
    print("=" * 60)

    print(f"Total documents: {len(files)}")
    print(f"Successfully analyzed: {len(word_counts)}")
    print(f"Failed documents: {len(failed_documents)}")
    print(f"Empty documents: {len(empty_documents)}")
    print(f"Exact duplicate documents: {len(duplicate_documents)}")

    print("\nWORD COUNT ANALYSIS")

    if word_counts:
        print(f"Total words: {sum(word_counts)}")
        print(f"Average words: {mean(word_counts):.2f}")
        print(f"Median words: {median(word_counts):.2f}")
        print(f"Minimum words: {min(word_counts)}")
        print(f"Maximum words: {max(word_counts)}")
        print(f"Documents below 100 words: {len(short_documents)}")

    print("\nCHARACTER COUNT ANALYSIS")

    if character_counts:
        print(f"Total characters: {sum(character_counts)}")
        print(f"Average characters: {mean(character_counts):.2f}")
        print(f"Minimum characters: {min(character_counts)}")
        print(f"Maximum characters: {max(character_counts)}")

    print("\nPDF PAGE ANALYSIS")

    if pdf_page_counts:
        print(f"Total PDF files: {len(pdf_page_counts)}")
        print(f"Total PDF pages: {sum(pdf_page_counts)}")
        print(f"Average pages: {mean(pdf_page_counts):.2f}")
        print(f"Maximum pages: {max(pdf_page_counts)}")

        print(
            "Multi-page PDFs:",
            sum(pages > 1 for pages in pdf_page_counts)
        )

        print(
            "Single-page PDFs:",
            sum(pages == 1 for pages in pdf_page_counts)
        )

    print("\nFILE FORMATS")

    for extension, count in sorted(format_counts.items()):
        print(f"{extension}: {count}")

    print("\nDEPARTMENT DISTRIBUTION")

    for department, count in sorted(department_counts.items()):
        print(f"{department}: {count}")

    print("\nVALIDATION ISSUES")

    for path, error in failed_documents:
        print(f"[ERROR] {path}: {error}")

    for path in empty_documents:
        print(f"[EMPTY] {path}")

    for current, original in duplicate_documents:
        print(f"[DUPLICATE] {current} == {original}")

    if short_documents:
        print("\nExamples of short documents:")

        for path, count in short_documents[:10]:
            print(f"{path}: {count} words")

    if failed_documents or empty_documents or duplicate_documents:
        print("\n[WARNING] Dataset issues detected")
    else:
        print("\n[SUCCESS] Basic content integrity checks passed")

    print("=" * 60)


if __name__ == "__main__":
    validate_dataset()
