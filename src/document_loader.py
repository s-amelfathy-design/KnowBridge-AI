
from pathlib import Path
from pypdf import PdfReader
from docx import Document


# Dataset directory
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"


def load_txt(file_path):
    """Extract text from a TXT file."""
    return file_path.read_text(encoding="utf-8-sig")


def load_pdf(file_path):
    """Extract text from all PDF pages."""
    reader = PdfReader(file_path)

    pages = []

    for page in reader.pages:
        pages.append(page.extract_text() or "")

    return "\n".join(pages)


def load_docx(file_path):
    """Extract text and tables from a Word document."""
    document = Document(file_path)

    content = [
        paragraph.text
        for paragraph in document.paragraphs
        if paragraph.text.strip()
    ]

    for table in document.tables:
        for row in table.rows:
            content.append(
                " | ".join(cell.text for cell in row.cells)
            )

    return "\n".join(content)


def load_document(file_path):
    """Select the correct loader based on file extension."""
    extension = file_path.suffix.lower()

    if extension == ".txt":
        return load_txt(file_path)

    elif extension == ".pdf":
        return load_pdf(file_path)

    elif extension == ".docx":
        return load_docx(file_path)

    else:
        raise ValueError(f"Unsupported file type: {extension}")



def load_pdf_pages(file_path):
    """Extract PDF text while preserving page numbers."""

    reader = PdfReader(file_path)

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        pages.append({
            "page_number": page_number,
            "text": text.strip(),
            "source": file_path.relative_to(DATA_DIR).as_posix()
        })

    return pages


# Test all dataset documents
if __name__ == "__main__":

    supported_extensions = {".pdf", ".docx", ".txt"}

    files = sorted(
        file_path
        for file_path in DATA_DIR.rglob("*")
        if file_path.is_file()
        and file_path.suffix.lower() in supported_extensions
    )

    successful = 0
    failed = 0

    print(f"Total documents found: {len(files)}")
    print("=" * 70)

    for file_path in files:
        try:
            text = load_document(file_path)

            if not text.strip():
                raise ValueError("No text extracted")

            print(
                f"[SUCCESS] {file_path.name} "
                f"| Characters: {len(text)}"
            )

            successful += 1

        except Exception as error:
            print(f"[FAILED] {file_path.name} | Error: {error}")
            failed += 1

    print("=" * 70)
    print(f"Total documents: {len(files)}")
    print(f"Successfully loaded: {successful}")
    print(f"Failed documents: {failed}")

