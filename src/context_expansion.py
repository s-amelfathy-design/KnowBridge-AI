
def build_parent_lookup(
    parent_chunks: list[dict]
) -> dict[str, dict]:
    """Build an efficient lookup index for parent chunks."""

    if not isinstance(parent_chunks, list):
        raise TypeError("Parent chunks must be a list")

    parent_lookup = {}

    for parent in parent_chunks:

        parent_id = parent["parent_id"]

        if parent_id in parent_lookup:
            raise ValueError(
                f"Duplicate parent ID: {parent_id}"
            )

        parent_lookup[parent_id] = parent

    return parent_lookup


def expand_child_context(
    child_chunk: dict,
    parent_lookup: dict[str, dict]
) -> dict:
    """Expand a child chunk using its associated parent."""

    if not isinstance(child_chunk, dict):
        raise TypeError("Child chunk must be a dictionary")

    if not isinstance(parent_lookup, dict):
        raise TypeError("Parent lookup must be a dictionary")

    # Step 1: Identify the associated parent
    child_id = child_chunk["child_id"]

    parent_id = child_chunk["parent_id"]

    if parent_id not in parent_lookup:

        raise KeyError(
            f"Parent not found for child {child_id}: "
            f"{parent_id}"
        )

    parent = parent_lookup[parent_id]

    # Step 2: Validate the document relationship
    if child_chunk["document_id"] != parent["document_id"]:

        raise ValueError(
            f"Document mismatch for child: {child_id}"
        )

    # Step 3: Validate structural context
    if child_chunk["group_index"] != parent["group_index"]:

        raise ValueError(
            f"Group mismatch for child: {child_id}"
        )

    # Step 4: Validate content relationship
    normalized_child = " ".join(
        child_chunk["text"].split()
    )

    normalized_parent = " ".join(
        parent["text"].split()
    )

    if (
        not normalized_child
        or f" {normalized_child} "
        not in f" {normalized_parent} "
    ):

        raise ValueError(
            f"Child content not found in parent: {child_id}"
        )

    child_words = len(normalized_child.split())

    parent_words = len(normalized_parent.split())

    # Step 5: Return expanded context
    return {
        "child_id": child_id,
        "parent_id": parent_id,
        "document_id": child_chunk["document_id"],
        "parent_heading": parent["parent_heading"],
        "section_headings": parent["section_headings"].copy(),

        "child_text": child_chunk["text"],
        "parent_text": parent["text"],

        "child_word_count": child_words,
        "parent_word_count": parent_words,

        "additional_context_words": (
            parent_words - child_words
        ),

        "expansion_ratio": round(
            parent_words / child_words,
            2
        ),

        "context_expanded": parent_words > child_words
    }



def expand_retrieved_children(
    retrieved_children: list[dict],
    parent_lookup: dict[str, dict]
) -> dict:
    """Expand retrieved children and deduplicate parent context."""

    if not isinstance(retrieved_children, list):
        raise TypeError(
            "Retrieved children must be a list"
        )

    if not isinstance(parent_lookup, dict):
        raise TypeError(
            "Parent lookup must be a dictionary"
        )

    expanded_parents = {}

    seen_child_ids = set()

    duplicate_child_count = 0

    original_parent_words = 0

    # Step 1: Process retrieved child chunks
    for child in retrieved_children:

        expanded = expand_child_context(
            child,
            parent_lookup
        )

        child_id = expanded["child_id"]

        parent_id = expanded["parent_id"]

        original_parent_words += (
            expanded["parent_word_count"]
        )

        # Step 2: Skip duplicate child references
        if child_id in seen_child_ids:

            duplicate_child_count += 1

            continue

        seen_child_ids.add(child_id)

        # Step 3: Create a unique parent record
        if parent_id not in expanded_parents:

            expanded_parents[parent_id] = {
                "parent_id": parent_id,
                "document_id": expanded["document_id"],
                "parent_heading": expanded["parent_heading"],
                "section_headings": (
                    expanded["section_headings"]
                ),
                "parent_text": expanded["parent_text"],
                "parent_word_count": (
                    expanded["parent_word_count"]
                ),
                "matched_children": []
            }

        # Step 4: Preserve retrieved child evidence
        expanded_parents[parent_id][
            "matched_children"
        ].append({
            "child_id": child_id,
            "child_text": expanded["child_text"],
            "child_word_count": (
                expanded["child_word_count"]
            )
        })

    # Step 5: Build the final parent collection
    contexts = list(
        expanded_parents.values()
    )

    for context in contexts:

        context["matched_child_count"] = len(
            context["matched_children"]
        )

    # Step 6: Calculate deduplication statistics
    optimized_parent_words = sum(
        context["parent_word_count"]
        for context in contexts
    )

    saved_words = (
        original_parent_words
        - optimized_parent_words
    )

    reduction_percentage = (
        round(
            saved_words
            / original_parent_words
            * 100,
            2
        )
        if original_parent_words
        else 0.0
    )

    return {
        "contexts": contexts,

        "statistics": {
            "retrieved_children": len(
                retrieved_children
            ),

            "unique_children": len(
                seen_child_ids
            ),

            "duplicate_children_removed": (
                duplicate_child_count
            ),

            "unique_parents": len(contexts),

            "duplicate_parent_references_removed": (
                len(seen_child_ids) - len(contexts)
            ),

            "original_parent_words": (
                original_parent_words
            ),

            "optimized_parent_words": (
                optimized_parent_words
            ),

            "saved_words": saved_words,

            "context_reduction_percentage": (
                reduction_percentage
            )
        }
    }
