
import re
from src.document_loader import DATA_DIR, load_document
from src.text_processor import normalize_text, clean_text


SUPPORTED_FORMATS = {".pdf", ".docx", ".txt"}


def validate_preprocessing():
    """Validate text preprocessing across the full dataset."""

    files = sorted(
        path for path in DATA_DIR.rglob("*")
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_FORMATS
    )

    successful = 0
    errors = []
    warnings = []

    total_original_chars = 0
    total_normalized_chars = 0
    total_cleaned_chars = 0

    modified_documents = 0

    for file_path in files:

        relative_path = file_path.relative_to(
            DATA_DIR
        ).as_posix()

        try:
            original_text = load_document(file_path)

            normalized_text = normalize_text(original_text)

            cleaned_text = clean_text(original_text)

            if not cleaned_text.strip():
                errors.append(
                    f"{relative_path}: Empty text after cleaning"
                )
                continue

            # Check normalization idempotency
            if normalize_text(normalized_text) != normalized_text:
                errors.append(
                    f"{relative_path}: Normalization is not idempotent"
                )

            # Check cleaning idempotency
            if clean_text(cleaned_text) != cleaned_text:
                errors.append(
                    f"{relative_path}: Cleaning is not idempotent"
                )

            original_chars = len(original_text)
            normalized_chars = len(normalized_text)
            cleaned_chars = len(cleaned_text)

            total_original_chars += original_chars
            total_normalized_chars += normalized_chars
            total_cleaned_chars += cleaned_chars

            if original_text != cleaned_text:
                modified_documents += 1

            reduction = (
                (original_chars - cleaned_chars)
                / original_chars * 100
                if original_chars else 0
            )

            # Flag unusually large content reductions
            if reduction > 20:
                warnings.append(
                    f"{relative_path}: "
                    f"Content reduction {reduction:.2f}%"
                )

            # Verify numerical values are preserved
            expected_lines = []

            for line in normalized_text.split("\n"):

                if re.fullmatch(
                    r"Page\s+\d+(?:\s+of\s+\d+)?",
                    line,
                    flags=re.IGNORECASE
                ):
                    continue

                expected_lines.append(line)

            original_numbers = re.findall(
                r"\d+",
                "\n".join(expected_lines)
            )

            cleaned_numbers = re.findall(
                r"\d+",
                cleaned_text
            )

            if original_numbers != cleaned_numbers:
                errors.append(
                    f"{relative_path}: Numerical values changed"
                )

            successful += 1

        except Exception as error:
            errors.append(
                f"{relative_path}: {error}"
            )

    total_reduction = (
        (total_original_chars - total_cleaned_chars)
        / total_original_chars * 100
        if total_original_chars else 0
    )

    print("=" * 60)
    print("KNOWBRIDGE AI - PREPROCESSING VALIDATION")
    print("=" * 60)

    print(f"Total documents: {len(files)}")
    print(f"Successfully processed: {successful}")
    print(f"Modified documents: {modified_documents}")
    print(f"Validation errors: {len(errors)}")
    print(f"Warnings: {len(warnings)}")

    print("\nCHARACTER ANALYSIS")

    print(f"Original characters: {total_original_chars}")
    print(f"Normalized characters: {total_normalized_chars}")
    print(f"Cleaned characters: {total_cleaned_chars}")

    print(
        f"Total content reduction: {total_reduction:.2f}%"
    )

    print("\nVALIDATION ISSUES")

    for error in errors:
        print(f"[ERROR] {error}")

    for warning in warnings:
        print(f"[WARNING] {warning}")

    if not errors:
        print("\n[SUCCESS] Preprocessing validation passed")
    else:
        print("\n[FAILED] Preprocessing validation failed")

    print("=" * 60)

    return not errors


if __name__ == "__main__":
    raise SystemExit(
        0 if validate_preprocessing() else 1
    )
