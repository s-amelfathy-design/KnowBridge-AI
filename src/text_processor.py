
import re
import unicodedata


def normalize_text(text: str) -> str:
    """Normalize extracted document text."""

    if not isinstance(text, str):
        raise TypeError("Input text must be a string")

    # Normalize Unicode characters
    text = unicodedata.normalize("NFC", text)

    # Normalize line endings
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Replace non-breaking spaces
    text = text.replace("\u00a0", " ")

    # Remove unwanted control characters
    text = re.sub(
        r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]",
        "",
        text
    )

    # Normalize horizontal whitespace
    text = re.sub(r"[ \t]+", " ", text)

    # Remove leading and trailing spaces from each line
    text = "\n".join(
        line.strip() for line in text.split("\n")
    )

    # Preserve paragraph boundaries
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def clean_text(text: str) -> str:
    """Remove non-informative artifacts from document text."""

    text = normalize_text(text)

    cleaned_lines = []

    for line in text.split("\n"):

        # Remove explicit standalone page numbers
        if re.fullmatch(
            r"Page\s+\d+(?:\s+of\s+\d+)?",
            line,
            flags=re.IGNORECASE
        ):
            continue

        # Remove decorative separator lines
        if re.fullmatch(r"[-=_*]{3,}", line):
            continue

        # Remove known synthetic document footer
        if line.lower() == "synthetic document for educational use.":
            continue

        cleaned_lines.append(line)

    text = "\n".join(cleaned_lines)

    return normalize_text(text)
