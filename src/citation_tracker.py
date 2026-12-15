
def build_page_word_ranges(
    document: dict
) -> list[dict]:
    """Map PDF pages to sequential document word offsets."""

    if not isinstance(document, dict):
        raise TypeError(
            "Document must be a dictionary"
        )

    pages = document.get("pages", [])

    if not isinstance(pages, list):
        raise TypeError(
            "Document pages must be a list"
        )

    if not pages:
        return []

    page_ranges = []

    current_offset = 0

    reconstructed_words = []

    previous_page_number = 0

    # Step 1: Process pages in document order
    for page in pages:

        page_number = page["page_number"]

        if (
            not isinstance(page_number, int)
            or isinstance(page_number, bool)
            or page_number <= previous_page_number
        ):

            raise ValueError(
                "Invalid or unordered page numbers"
            )

        previous_page_number = page_number

        page_words = page["text"].split()

        word_count = len(page_words)

        if page.get("word_count") != word_count:

            raise ValueError(
                f"Page word count mismatch: "
                f"page {page_number}"
            )

        # Step 2: Calculate page boundaries
        start_word = current_offset

        end_word = start_word + word_count

        page_ranges.append({
            "page_number": page_number,
            "start_word": start_word,
            "end_word": end_word,
            "word_count": word_count,
            "is_empty": word_count == 0
        })

        reconstructed_words.extend(
            page_words
        )

        current_offset = end_word

    # Step 3: Validate the page-to-document alignment
    original_words = document["text"].split()

    if reconstructed_words != original_words:

        raise ValueError(
            "Page content does not match document text: "
            f"{document['document_id']}"
        )

    # Step 4: Return page offset mapping
    return page_ranges
