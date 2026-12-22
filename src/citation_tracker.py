from copy import deepcopy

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



def build_parent_word_ranges(
    document: dict,
    parent_chunks: list[dict]
) -> list[dict]:
    """Map parent chunks to original document word offsets."""

    if not isinstance(document, dict):
        raise TypeError(
            "Document must be a dictionary"
        )

    if not isinstance(parent_chunks, list):
        raise TypeError(
            "Parent chunks must be a list"
        )

    document_id = document["document_id"]

    original_words = document["text"].split()

    parent_ranges = []

    seen_parent_ids = set()

    current_offset = 0

    # Step 1: Process parents in document order
    for parent in parent_chunks:

        parent_id = parent["parent_id"]

        if parent_id in seen_parent_ids:

            raise ValueError(
                f"Duplicate parent ID: {parent_id}"
            )

        seen_parent_ids.add(parent_id)

        # Step 2: Validate document relationship
        if parent["document_id"] != document_id:

            raise ValueError(
                f"Document mismatch: {parent_id}"
            )

        parent_words = parent["text"].split()

        word_count = len(parent_words)

        if word_count == 0:

            raise ValueError(
                f"Empty parent chunk: {parent_id}"
            )

        if parent["word_count"] != word_count:

            raise ValueError(
                f"Parent word count mismatch: {parent_id}"
            )

        # Step 3: Calculate parent offsets
        start_word = current_offset

        end_word = start_word + word_count

        # Step 4: Verify exact content alignment
        expected_words = original_words[
            start_word:end_word
        ]

        if parent_words != expected_words:

            raise ValueError(
                f"Parent content alignment failed: "
                f"{parent_id}"
            )

        # Step 5: Store the parent range
        parent_ranges.append({
            "parent_id": parent_id,
            "document_id": document_id,
            "group_index": parent["group_index"],
            "parent_heading": parent["parent_heading"],
            "start_word": start_word,
            "end_word": end_word,
            "word_count": word_count
        })

        current_offset = end_word

    # Step 6: Validate complete document coverage
    if current_offset != len(original_words):

        raise ValueError(
            f"Incomplete parent word coverage: "
            f"{document_id}"
        )

    return parent_ranges



def build_child_word_ranges(
    document: dict,
    parent_chunks: list[dict],
    child_chunks: list[dict]
) -> list[dict]:
    """Map child chunks to local and global word offsets."""

    if not isinstance(child_chunks, list):
        raise TypeError(
            "Child chunks must be a list"
        )

    document_id = document["document_id"]

    original_words = document["text"].split()

    # Step 1: Build validated parent ranges
    parent_ranges = build_parent_word_ranges(
        document,
        parent_chunks
    )

    parent_range_lookup = {
        parent["parent_id"]: parent
        for parent in parent_ranges
    }

    # Track the current local offset for each parent
    local_offsets = {
        parent["parent_id"]: 0
        for parent in parent_ranges
    }

    next_child_indices = {
        parent["parent_id"]: 0
        for parent in parent_ranges
    }

    child_ranges = []

    seen_child_ids = set()

    current_global_offset = 0

    # Step 2: Process child chunks
    for child in child_chunks:

        child_id = child["child_id"]

        parent_id = child["parent_id"]

        if child_id in seen_child_ids:

            raise ValueError(
                f"Duplicate child ID: {child_id}"
            )

        seen_child_ids.add(child_id)

        if child["document_id"] != document_id:

            raise ValueError(
                f"Document mismatch: {child_id}"
            )

        if parent_id not in parent_range_lookup:

            raise ValueError(
                f"Parent not found: {child_id}"
            )

        parent_range = parent_range_lookup[parent_id]

        if child["group_index"] != parent_range["group_index"]:

            raise ValueError(
                f"Group index mismatch: {child_id}"
            )

        if child["child_index"] != next_child_indices[parent_id]:

            raise ValueError(
                f"Invalid child order: {child_id}"
            )

        child_words = child["text"].split()

        word_count = len(child_words)

        if word_count == 0:

            raise ValueError(
                f"Empty child chunk: {child_id}"
            )

        if child["word_count"] != word_count:

            raise ValueError(
                f"Child word count mismatch: {child_id}"
            )

        # Step 3: Calculate local offsets
        local_start = local_offsets[parent_id]

        local_end = local_start + word_count

        # Step 4: Calculate global offsets
        start_word = (
            parent_range["start_word"] + local_start
        )

        end_word = (
            parent_range["start_word"] + local_end
        )

        # Step 5: Validate parent boundaries
        if end_word > parent_range["end_word"]:

            raise ValueError(
                f"Child exceeds parent boundaries: "
                f"{child_id}"
            )

        # Validate global document order
        if start_word != current_global_offset:

            raise ValueError(
                f"Invalid global child order: {child_id}"
            )

        # Step 6: Validate exact content alignment
        expected_words = original_words[
            start_word:end_word
        ]

        if child_words != expected_words:

            raise ValueError(
                f"Child content alignment failed: "
                f"{child_id}"
            )

        # Step 7: Store child range
        child_ranges.append({
            "child_id": child_id,
            "parent_id": parent_id,
            "document_id": document_id,
            "group_index": child["group_index"],
            "child_index": child["child_index"],
            "start_word": start_word,
            "end_word": end_word,
            "local_start_word": local_start,
            "local_end_word": local_end,
            "word_count": word_count
        })

        local_offsets[parent_id] = local_end

        next_child_indices[parent_id] += 1

        current_global_offset = end_word

    # Step 8: Validate complete parent coverage
    for parent_range in parent_ranges:

        parent_id = parent_range["parent_id"]

        if (
            local_offsets[parent_id]
            != parent_range["word_count"]
        ):

            raise ValueError(
                f"Incomplete child coverage: {parent_id}"
            )

    # Step 9: Validate complete document coverage
    if current_global_offset != len(original_words):

        raise ValueError(
            f"Incomplete document coverage: {document_id}"
        )

    return child_ranges



def assign_pages_to_word_range(
    start_word: int,
    end_word: int,
    page_ranges: list[dict]
) -> dict:
    """Identify PDF pages overlapping a document word range."""

    # Step 1: Validate input offsets
    if (
        not isinstance(start_word, int)
        or isinstance(start_word, bool)
        or not isinstance(end_word, int)
        or isinstance(end_word, bool)
    ):

        raise TypeError(
            "Word offsets must be integers"
        )

    if start_word < 0 or end_word <= start_word:

        raise ValueError(
            "Invalid word range"
        )

    if not isinstance(page_ranges, list):

        raise TypeError(
            "Page ranges must be a list"
        )

    # Handle documents without page information
    if not page_ranges:

        return {
            "page_numbers": [],
            "start_page": None,
            "end_page": None,
            "page_count": 0,
            "page_spans": [],
            "mapped_word_count": 0,
            "citation_type": "document_level"
        }

    # Step 2: Check document boundaries
    document_end = page_ranges[-1]["end_word"]

    if end_word > document_end:

        raise ValueError(
            "Word range exceeds document boundaries"
        )

    page_spans = []

    # Step 3: Calculate page intersections
    for page in page_ranges:

        if page["is_empty"]:
            continue

        overlap_start = max(
            start_word,
            page["start_word"]
        )

        overlap_end = min(
            end_word,
            page["end_word"]
        )

        if overlap_start < overlap_end:

            page_spans.append({
                "page_number": page["page_number"],

                "start_word": overlap_start,

                "end_word": overlap_end,

                "local_start_word": (
                    overlap_start - page["start_word"]
                ),

                "local_end_word": (
                    overlap_end - page["start_word"]
                ),

                "word_count": (
                    overlap_end - overlap_start
                )
            })

    # Step 4: Validate complete word coverage
    mapped_word_count = sum(
        span["word_count"]
        for span in page_spans
    )

    expected_word_count = (
        end_word - start_word
    )

    if mapped_word_count != expected_word_count:

        raise ValueError(
            "Incomplete page coverage"
        )

    # Step 5: Build citation page information
    page_numbers = [
        span["page_number"]
        for span in page_spans
    ]

    return {
        "page_numbers": page_numbers,

        "start_page": page_numbers[0],

        "end_page": page_numbers[-1],

        "page_count": len(page_numbers),

        "page_spans": page_spans,

        "mapped_word_count": mapped_word_count,

        "citation_type": "page_level"
    }



def attach_citation_metadata(
    document: dict,
    hierarchical_result: dict
) -> dict:
    """Attach source citations to all parent and child chunks."""

    if not isinstance(document, dict):
        raise TypeError("Document must be a dictionary")

    if not isinstance(hierarchical_result, dict):
        raise TypeError(
            "Hierarchical result must be a dictionary"
        )

    document_id = document["document_id"]

    if hierarchical_result["document_id"] != document_id:
        raise ValueError(
            "Document and hierarchical result ID mismatch"
        )

    # Step 1: Preserve the original result
    enriched_result = deepcopy(
        hierarchical_result
    )

    parents = enriched_result["parents"]

    children = enriched_result["children"]

    metadata = document["metadata"]

    # Step 2: Generate page and chunk word ranges
    page_ranges = build_page_word_ranges(
        document
    )

    parent_ranges = build_parent_word_ranges(
        document,
        parents
    )

    child_ranges = build_child_word_ranges(
        document,
        parents,
        children
    )

    # Do not silently downgrade PDF citations
    if (
        str(metadata.get("file_type", "")).lower() == "pdf"
        and document["text"].strip()
        and not page_ranges
    ):
        raise ValueError(
            f"Missing PDF page information: {document_id}"
        )

    # Step 3: Build range lookups
    parent_lookup = {
        item["parent_id"]: item
        for item in parent_ranges
    }

    child_lookup = {
        item["child_id"]: item
        for item in child_ranges
    }

    # Step 4: Attach citations to each chunk
    for collection_name in ["parents", "children"]:

        for chunk in enriched_result[collection_name]:

            is_parent = collection_name == "parents"

            chunk_id = (
                chunk["parent_id"]
                if is_parent
                else chunk["child_id"]
            )

            word_range = (
                parent_lookup[chunk_id]
                if is_parent
                else child_lookup[chunk_id]
            )

            page_info = assign_pages_to_word_range(
                word_range["start_word"],
                word_range["end_word"],
                page_ranges
            )

            chunk["citation"] = {
                "chunk_id": chunk_id,
                "chunk_level": chunk["chunk_level"],

                "document_id": document_id,
                "policy_id": metadata.get("policy_id"),
                "document_title": metadata.get("title"),
                "source": document.get("source"),
                "file_name": metadata.get("file_name"),
                "file_type": metadata.get("file_type"),

                "version": metadata.get("version"),
                "status": metadata.get("status"),
                "effective_date": metadata.get(
                    "effective_date"
                ),

                "parent_heading": chunk.get(
                    "parent_heading"
                ),

                "start_word": word_range["start_word"],
                "end_word": word_range["end_word"],
                "word_count": word_range["word_count"],

                **page_info
            }

            if not is_parent:

                chunk["citation"]["parent_id"] = (
                    chunk["parent_id"]
                )

                chunk["citation"]["local_start_word"] = (
                    word_range["local_start_word"]
                )

                chunk["citation"]["local_end_word"] = (
                    word_range["local_end_word"]
                )

    # Step 5: Calculate citation statistics
    all_chunks = parents + children

    enriched_result["citation_statistics"] = {
        "total_parents": len(parents),

        "total_children": len(children),

        "parents_with_citations": sum(
            "citation" in parent
            for parent in parents
        ),

        "children_with_citations": sum(
            "citation" in child
            for child in children
        ),

        "page_level_citations": sum(
            chunk["citation"]["citation_type"]
            == "page_level"
            for chunk in all_chunks
        ),

        "document_level_citations": sum(
            chunk["citation"]["citation_type"]
            == "document_level"
            for chunk in all_chunks
        ),

        "multi_page_citations": sum(
            chunk["citation"]["page_count"] > 1
            for chunk in all_chunks
        ),

        "total_source_pages": len(page_ranges),

        "empty_source_pages": sum(
            page["is_empty"]
            for page in page_ranges
        )
    }

    enriched_result["page_ranges"] = page_ranges

    return enriched_result



def validate_citation_metadata(
    document: dict,
    hierarchical_result: dict
) -> dict:
    """Validate citation metadata against original document content."""

    errors = []

    parents = hierarchical_result["parents"]

    children = hierarchical_result["children"]

    # Step 1: Reconstruct expected citation metadata
    expected_result = attach_citation_metadata(
        document,
        hierarchical_result
    )

    expected_parents = {
        parent["parent_id"]: parent["citation"]
        for parent in expected_result["parents"]
    }

    expected_children = {
        child["child_id"]: child["citation"]
        for child in expected_result["children"]
    }

    validated_parents = 0

    validated_children = 0

    missing_citations = 0

    citation_mismatches = 0

    invalid_page_references = 0

    invalid_word_ranges = 0

    relationship_mismatches = 0

    # Step 2: Identify valid source pages
    valid_pages = {
        page["page_number"]
        for page in expected_result["page_ranges"]
        if not page["is_empty"]
    }

    # Step 3: Build actual parent lookup
    parent_lookup = {
        parent["parent_id"]: parent
        for parent in parents
    }

    # Step 4: Validate parent and child citations
    for collection_name in ["parents", "children"]:

        for chunk in hierarchical_result[collection_name]:

            initial_error_count = len(errors)

            is_parent = collection_name == "parents"

            chunk_id = (
                chunk["parent_id"]
                if is_parent
                else chunk["child_id"]
            )

            citation = chunk.get("citation")

            if not isinstance(citation, dict):

                missing_citations += 1

                errors.append(
                    f"Missing citation: {chunk_id}"
                )

                continue

            expected_citation = (
                expected_parents[chunk_id]
                if is_parent
                else expected_children[chunk_id]
            )

            # Validate complete citation metadata
            if citation != expected_citation:

                citation_mismatches += 1

                mismatched_fields = sorted(
                    field
                    for field in (
                        set(citation)
                        | set(expected_citation)
                    )
                    if (
                        field not in citation
                        or field not in expected_citation
                        or citation[field]
                        != expected_citation[field]
                    )
                )

                errors.append(
                    f"Citation mismatch: {chunk_id} | "
                    f"Fields: {mismatched_fields}"
                )

            # Validate word offsets
            start_word = citation.get("start_word")

            end_word = citation.get("end_word")

            word_count = citation.get("word_count")

            range_valid = (
                type(start_word) is int
                and type(end_word) is int
                and type(word_count) is int
                and 0 <= start_word < end_word
                and end_word - start_word == word_count
                and start_word
                == expected_citation["start_word"]
                and end_word
                == expected_citation["end_word"]
            )

            if not range_valid:

                invalid_word_ranges += 1

                errors.append(
                    f"Invalid word range: {chunk_id}"
                )

            # Validate source page references
            page_numbers = citation.get("page_numbers")

            pages_valid = (
                isinstance(page_numbers, list)
                and all(
                    type(page) is int
                    and page in valid_pages
                    for page in page_numbers
                )
                and page_numbers
                == expected_citation["page_numbers"]
            )

            if not pages_valid:

                invalid_page_references += 1

                errors.append(
                    f"Invalid page references: {chunk_id}"
                )

            # Validate parent-child citation relationship
            if not is_parent:

                parent = parent_lookup.get(
                    chunk["parent_id"]
                )

                parent_citation = (
                    parent.get("citation")
                    if parent is not None
                    else None
                )

                relationship_valid = (
                    isinstance(parent_citation, dict)
                    and citation.get("parent_id")
                    == chunk["parent_id"]
                    and range_valid
                    and pages_valid
                )

                if relationship_valid:

                    parent_start = parent_citation.get(
                        "start_word"
                    )

                    parent_end = parent_citation.get(
                        "end_word"
                    )

                    parent_pages = parent_citation.get(
                        "page_numbers"
                    )

                    relationship_valid = (
                        type(parent_start) is int
                        and type(parent_end) is int
                        and parent_start <= start_word
                        and end_word <= parent_end
                        and isinstance(parent_pages, list)
                        and all(
                            page in parent_pages
                            for page in page_numbers
                        )
                    )

                if not relationship_valid:

                    relationship_mismatches += 1

                    errors.append(
                        f"Parent-child citation mismatch: "
                        f"{chunk_id}"
                    )

            # Count successfully validated chunks
            if len(errors) == initial_error_count:

                if is_parent:
                    validated_parents += 1
                else:
                    validated_children += 1

    # Step 5: Validate citation statistics
    statistics_valid = (
        hierarchical_result.get("citation_statistics")
        == expected_result["citation_statistics"]
    )

    if not statistics_valid:

        errors.append(
            "Citation statistics mismatch"
        )

    # Step 6: Validate page mapping
    page_ranges_valid = (
        hierarchical_result.get("page_ranges")
        == expected_result["page_ranges"]
    )

    if not page_ranges_valid:

        errors.append(
            "Page range mapping mismatch"
        )

    # Step 7: Return validation report
    return {
        "total_parents": len(parents),
        "total_children": len(children),

        "validated_parents": validated_parents,
        "validated_children": validated_children,

        "missing_citations": missing_citations,

        "citation_mismatches": citation_mismatches,

        "invalid_page_references": (
            invalid_page_references
        ),

        "invalid_word_ranges": invalid_word_ranges,

        "relationship_mismatches": (
            relationship_mismatches
        ),

        "statistics_valid": statistics_valid,

        "page_ranges_valid": page_ranges_valid,

        "total_errors": len(errors),

        "validation_passed": len(errors) == 0,

        "errors": errors
    }
