import re

def fixed_size_chunking(
    text: str,
    chunk_size: int = 100
) -> list[str]:
    """Split text into fixed-size word-based chunks."""

    if not isinstance(text, str):
        raise TypeError("Input text must be a string")

    if not isinstance(chunk_size, int) or isinstance(chunk_size, bool):
        raise TypeError("Chunk size must be an integer")

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero")

    words = text.split()

    if not words:
        return []

    chunks = []

    for start in range(0, len(words), chunk_size):

        end = start + chunk_size

        chunk_words = words[start:end]

        chunk_text = " ".join(chunk_words)

        chunks.append(chunk_text)

    return chunks


def sliding_window_chunking(
    text: str,
    chunk_size: int = 100,
    overlap: int = 20
) -> list[str]:
    """Split text into overlapping word-based chunks."""

    if not isinstance(text, str):
        raise TypeError("Input text must be a string")

    if not isinstance(chunk_size, int) or isinstance(chunk_size, bool):
        raise TypeError("Chunk size must be an integer")

    if not isinstance(overlap, int) or isinstance(overlap, bool):
        raise TypeError("Overlap must be an integer")

    if chunk_size <= 0:
        raise ValueError(
            "Chunk size must be greater than zero"
        )

    if overlap < 0:
        raise ValueError(
            "Overlap cannot be negative"
        )

    if overlap >= chunk_size:
        raise ValueError(
            "Overlap must be smaller than chunk size"
        )

    words = text.split()

    if not words:
        return []

    step_size = chunk_size - overlap

    chunks = []

    for start in range(0, len(words), step_size):

        end = start + chunk_size

        chunk_words = words[start:end]

        chunk_text = " ".join(chunk_words)

        chunks.append(chunk_text)

        # Stop when the end of the document is reached
        if end >= len(words):
            break

    return chunks



def recursive_chunking(
    text: str,
    chunk_size: int = 100,
    separators: tuple[str, ...] = (
        "\n\n",
        "\n",
        ". ",
        "! ",
        "? "
    )
) -> list[str]:
    """Split text recursively using structural separators."""

    if not isinstance(text, str):
        raise TypeError("Input text must be a string")

    if not isinstance(chunk_size, int) or isinstance(chunk_size, bool):
        raise TypeError("Chunk size must be an integer")

    if chunk_size <= 0:
        raise ValueError(
            "Chunk size must be greater than zero"
        )

    text = text.strip()

    if not text:
        return []

    if len(text.split()) <= chunk_size:
        return [text]

    def split_recursively(
        current_text: str,
        remaining_separators: tuple[str, ...]
    ) -> list[str]:

        current_text = current_text.strip()

        if not current_text:
            return []

        # Stop recursion when the text fits
        if len(current_text.split()) <= chunk_size:
            return [current_text]

        # Final fallback: split by words
        if not remaining_separators:

            return fixed_size_chunking(
                current_text,
                chunk_size
            )

        separator = remaining_separators[0]

        if separator not in current_text:

            return split_recursively(
                current_text,
                remaining_separators[1:]
            )

        parts = current_text.split(separator)

        # Preserve separators and punctuation
        parts = [
            part + separator
            if index < len(parts) - 1
            else part
            for index, part in enumerate(parts)
        ]

        chunks = []
        current_chunk = ""

        for part in parts:

            if not part.strip():
                continue

            if len(part.split()) > chunk_size:

                if current_chunk.strip():
                    chunks.append(current_chunk.strip())
                    current_chunk = ""

                chunks.extend(
                    split_recursively(
                        part,
                        remaining_separators[1:]
                    )
                )

            else:

                candidate = current_chunk + part

                if len(candidate.split()) <= chunk_size:

                    current_chunk = candidate

                else:

                    if current_chunk.strip():
                        chunks.append(
                            current_chunk.strip()
                        )

                    current_chunk = part

        if current_chunk.strip():
            chunks.append(current_chunk.strip())

        return chunks

    return split_recursively(text, separators)


def extract_parent_headings(text: str) -> dict[str, str]:
    """Extract main topic headings from the table of contents."""

    parent_headings = {}

    in_table_of_contents = False

    heading_pattern = re.compile(
        r"^(\d+)\.\s+(.+)$"
    )

    for line in text.splitlines():

        line = line.strip()

        if line == "Table of Contents":

            in_table_of_contents = True
            continue

        if not in_table_of_contents:
            continue

        if not line:
            continue

        match = heading_pattern.fullmatch(line)

        if not match:
            break

        section_number = match.group(1)
        section_title = match.group(2)

        if section_number in parent_headings:
            break

        parent_headings[section_number] = (
            f"{section_number}. {section_title}"
        )

    return parent_headings



def structure_aware_chunking(
    text: str,
    chunk_size: int = 100
) -> list[dict]:
    """Split documents using structural headings and parent context."""

    if not isinstance(text, str):
        raise TypeError("Input text must be a string")

    if not isinstance(chunk_size, int) or isinstance(chunk_size, bool):
        raise TypeError("Chunk size must be an integer")

    if chunk_size <= 0:
        raise ValueError(
            "Chunk size must be greater than zero"
        )

    if not text.strip():
        return []

    # Extract main topic headings
    parent_headings = extract_parent_headings(text)

    # Detect numbered subsection headings
    heading_pattern = re.compile(
        r"^(\d+(?:\.\d+)+)\s+(.+)$"
    )

    known_headings = {
        "Executive Summary",
        "Table of Contents",
        "Document Governance",
        "Operational Workflow",
        "Practical Examples",
        "Exceptions and Special Cases",
        "Related Documents"
    }

    sections = []

    current_heading = "Document Introduction"
    current_parent = None
    current_lines = []

    for line in text.splitlines():

        line = line.strip()

        heading_match = heading_pattern.fullmatch(line)

        is_heading = (
            bool(heading_match)
            or line in known_headings
        )

        if is_heading:

            if any(item.strip() for item in current_lines):

                sections.append({
                    "heading": current_heading,
                    "parent_heading": current_parent,
                    "text": "\n".join(current_lines).strip()
                })

            current_heading = line
            current_parent = None

            # Identify the parent topic
            if heading_match:

                section_number = heading_match.group(1)

                parent_number = section_number.split(".")[0]

                current_parent = parent_headings.get(
                    parent_number
                )

            current_lines = [line]

        else:

            current_lines.append(line)

    # Save the final section
    if any(item.strip() for item in current_lines):

        sections.append({
            "heading": current_heading,
            "parent_heading": current_parent,
            "text": "\n".join(current_lines).strip()
        })

    # Split oversized sections recursively
    chunks = []

    for section in sections:

        section_chunks = recursive_chunking(
            section["text"],
            chunk_size=chunk_size
        )

        for chunk_text in section_chunks:

            chunks.append({
                "chunk_index": len(chunks),
                "parent_heading": section["parent_heading"],
                "section_heading": section["heading"],
                "text": chunk_text,
                "word_count": len(chunk_text.split())
            })

    return chunks


def merge_small_chunks(
    chunks: list[dict],
    max_chunk_size: int = 100
) -> list[dict]:
    """Merge adjacent chunks belonging to the same parent section."""

    if not isinstance(chunks, list):
        raise TypeError("Chunks must be a list")

    if (
        not isinstance(max_chunk_size, int)
        or isinstance(max_chunk_size, bool)
    ):
        raise TypeError("Maximum chunk size must be an integer")

    if max_chunk_size <= 0:
        raise ValueError(
            "Maximum chunk size must be greater than zero"
        )

    if not chunks:
        return []

    merged_chunks = []
    current_chunk = None

    for chunk in chunks:

        text = chunk["text"]
        word_count = len(text.split())
        parent = chunk["parent_heading"]

        if word_count > max_chunk_size:
            raise ValueError(
                "Input chunk exceeds maximum chunk size"
            )

        if not text.strip():
            continue

        # Initialize the first chunk
        if current_chunk is None:

            current_chunk = {
                "parent_heading": parent,
                "section_headings": [
                    chunk["section_heading"]
                ],
                "text": text,
                "word_count": word_count
            }

            continue

        # Check whether the chunks belong to the same topic
        same_parent = (
            parent is not None
            and current_chunk["parent_heading"] == parent
        )

        combined_word_count = (
            current_chunk["word_count"] + word_count
        )

        # Merge only when the parent and size conditions are met
        if same_parent and combined_word_count <= max_chunk_size:

            current_chunk["text"] += "\n\n" + text

            current_chunk["word_count"] = combined_word_count

            if chunk["section_heading"] not in current_chunk["section_headings"]:

                current_chunk["section_headings"].append(
                    chunk["section_heading"]
                )

        else:

            merged_chunks.append(current_chunk)

            current_chunk = {
                "parent_heading": parent,
                "section_headings": [
                    chunk["section_heading"]
                ],
                "text": text,
                "word_count": word_count
            }

    # Save the final chunk
    if current_chunk is not None:
        merged_chunks.append(current_chunk)

    # Assign new sequential chunk indexes
    for index, chunk in enumerate(merged_chunks):
        chunk["chunk_index"] = index

    return merged_chunks



def split_into_sentences(text: str) -> list[str]:
    """Split text while preserving numbered list items."""

    if not isinstance(text, str):
        raise TypeError("Input text must be a string")

    if not text.strip():
        return []

    sentences = []

    sentence_pattern = re.compile(
        r"(?<=[.!?])\s+"
    )

    numbered_prefix_pattern = re.compile(
        r"^(\d+\.)\s+"
    )

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        # Preserve numbered list prefixes
        prefix_match = numbered_prefix_pattern.match(line)

        prefix = ""

        if prefix_match:

            prefix = prefix_match.group(1) + " "

            line = line[prefix_match.end():]

        # Split the remaining sentence content
        parts = sentence_pattern.split(line)

        # Restore the numbered prefix
        if prefix and parts:
            parts[0] = prefix + parts[0]

        for part in parts:

            normalized = " ".join(part.split())

            if normalized:
                sentences.append(normalized)

    return sentences



def detect_semantic_breakpoints(
    similarities: list[float],
    similarity_threshold: float = 0.25
) -> list[int]:
    """Detect semantic boundaries using similarity scores."""

    if not isinstance(similarities, list):
        raise TypeError("Similarities must be a list")

    if not -1.0 <= similarity_threshold <= 1.0:
        raise ValueError(
            "Similarity threshold must be between -1 and 1"
        )

    breakpoints = []

    for index, similarity in enumerate(similarities):

        if not -1.0 <= similarity <= 1.0:
            raise ValueError(
                "Similarity score must be between -1 and 1"
            )

        if similarity < similarity_threshold:

            breakpoints.append(index + 1)

    return breakpoints



def semantic_chunking(
    text: str,
    similarity_threshold: float = 0.25,
    max_chunk_size: int = 100,
    min_chunk_size: int = 10,
    threshold_mode: str = "fixed",
    percentile: float = 20.0
) -> list[dict]:
    """Split text into semantically related chunks."""

    from src.embedding_service import (
        generate_embeddings,
        calculate_adjacent_similarities
    )

    # Validate inputs
    if not isinstance(text, str):
        raise TypeError("Input text must be a string")

    if not -1.0 <= similarity_threshold <= 1.0:
        raise ValueError(
            "Similarity threshold must be between -1 and 1"
        )

    if threshold_mode not in {"fixed", "dynamic"}:
        raise ValueError(
            "Threshold mode must be 'fixed' or 'dynamic'"
        )

    if not 0 <= percentile <= 100:
        raise ValueError(
            "Percentile must be between 0 and 100"
        )

    if (
        not isinstance(max_chunk_size, int)
        or isinstance(max_chunk_size, bool)
        or not isinstance(min_chunk_size, int)
        or isinstance(min_chunk_size, bool)
    ):
        raise TypeError("Chunk sizes must be integers")

    if min_chunk_size <= 0:
        raise ValueError(
            "Minimum chunk size must be greater than zero"
        )

    if max_chunk_size < min_chunk_size:
        raise ValueError(
            "Maximum chunk size must be at least the minimum"
        )

    # Step 1: Split text into sentences
    sentences = split_into_sentences(text)

    if not sentences:
        return []

    # Initialize threshold
    effective_threshold = similarity_threshold

    # Step 2: Generate embeddings and detect breakpoints
    if len(sentences) > 1:

        embeddings = generate_embeddings(sentences)

        similarities = calculate_adjacent_similarities(
            embeddings
        )

        # Calculate adaptive threshold when requested
        if threshold_mode == "dynamic":

            effective_threshold = calculate_dynamic_threshold(
                similarities,
                percentile=percentile,
                default_threshold=similarity_threshold
            )

        breakpoints = set(
            detect_semantic_breakpoints(
                similarities,
                effective_threshold
            )
        )

    else:
        breakpoints = set()

    # Step 3: Build semantic groups
    semantic_groups = []

    current_sentences = []
    current_word_count = 0

    for index, sentence in enumerate(sentences):

        sentence_word_count = len(sentence.split())

        semantic_boundary = (
            index in breakpoints
            and current_word_count >= min_chunk_size
        )

        size_boundary = (
            current_word_count + sentence_word_count
            > max_chunk_size
        )

        if current_sentences and (
            semantic_boundary or size_boundary
        ):

            semantic_groups.append(current_sentences)

            current_sentences = []
            current_word_count = 0

        # Handle oversized sentences
        if sentence_word_count > max_chunk_size:

            oversized_chunks = fixed_size_chunking(
                sentence,
                chunk_size=max_chunk_size
            )

            for part in oversized_chunks:
                semantic_groups.append([part])

            continue

        current_sentences.append(sentence)
        current_word_count += sentence_word_count

    # Save final semantic group
    if current_sentences:
        semantic_groups.append(current_sentences)

    # Step 4: Build structured chunk records
    chunks = []

    for group in semantic_groups:

        chunk_text = " ".join(group)

        chunks.append({
            "chunk_index": len(chunks),
            "chunking_strategy": "semantic",
            "threshold_mode": threshold_mode,
            "similarity_threshold": effective_threshold,
            "percentile": (
                percentile
                if threshold_mode == "dynamic"
                else None
            ),
            "text": chunk_text,
            "word_count": len(chunk_text.split()),
            "sentence_unit_count": len(group)
        })

    return chunks



def calculate_dynamic_threshold(
    similarities: list[float],
    percentile: float = 20.0,
    default_threshold: float = 0.25
) -> float:
    """Calculate an adaptive similarity threshold."""

    import numpy as np

    if not isinstance(similarities, list):
        raise TypeError("Similarities must be a list")

    if not 0 <= percentile <= 100:
        raise ValueError(
            "Percentile must be between 0 and 100"
        )

    if not -1.0 <= default_threshold <= 1.0:
        raise ValueError(
            "Default threshold must be between -1 and 1"
        )

    # Handle documents with no similarity scores
    if not similarities:
        return default_threshold

    scores = np.asarray(
        similarities,
        dtype=np.float64
    )

    if scores.ndim != 1:
        raise ValueError(
            "Similarity scores must be one-dimensional"
        )

    if not np.isfinite(scores).all():
        raise ValueError(
            "Similarity scores contain invalid values"
        )

    if np.any(scores < -1.0) or np.any(scores > 1.0):
        raise ValueError(
            "Similarity scores must be between -1 and 1"
        )

    # Calculate percentile-based threshold
    threshold = np.percentile(
        scores,
        percentile
    )

    return float(threshold)


def group_chunks_by_parent(
    chunks: list[dict]
) -> list[dict]:
    """Group consecutive structural chunks by parent topic."""

    if not isinstance(chunks, list):
        raise TypeError("Chunks must be a list")

    if not chunks:
        return []

    groups = []
    current_group = None

    for chunk in chunks:

        parent = chunk["parent_heading"]
        heading = chunk["section_heading"]
        text = chunk["text"]

        if not text.strip():
            continue

        same_parent = (
            current_group is not None
            and parent is not None
            and current_group["parent_heading"] == parent
        )

        if same_parent:

            current_group["text"] += "\n\n" + text

            if heading not in current_group["section_headings"]:
                current_group["section_headings"].append(
                    heading
                )

        else:

            if current_group is not None:
                groups.append(current_group)

            current_group = {
                "parent_heading": parent,
                "section_headings": [heading],
                "text": text
            }

    if current_group is not None:
        groups.append(current_group)

    for index, group in enumerate(groups):

        group["group_index"] = index

        group["word_count"] = len(
            group["text"].split()
        )

    return groups


def structure_aware_semantic_chunking(
    text: str,
    max_chunk_size: int = 100,
    min_chunk_size: int = 10,
    similarity_threshold: float = 0.25,
    threshold_mode: str = "dynamic",
    percentile: float = 20.0
) -> list[dict]:
    """Combine structural boundaries with semantic chunking."""

    # Step 1: Extract structural chunks
    structural_chunks = structure_aware_chunking(
        text,
        chunk_size=max_chunk_size
    )

    if not structural_chunks:
        return []

    # Step 2: Group chunks by parent topic
    groups = group_chunks_by_parent(
        structural_chunks
    )

    final_chunks = []

    # Step 3: Apply semantic chunking to each group
    for group in groups:

        semantic_chunks = semantic_chunking(
            group["text"],
            similarity_threshold=similarity_threshold,
            max_chunk_size=max_chunk_size,
            min_chunk_size=min_chunk_size,
            threshold_mode=threshold_mode,
            percentile=percentile
        )

        # Step 4: Preserve structural metadata
        for chunk in semantic_chunks:

            final_chunks.append({
                "chunk_index": len(final_chunks),
                "chunking_strategy": "structure_aware_semantic",
                "group_index": group["group_index"],
                "parent_heading": group["parent_heading"],
                "group_section_headings": group["section_headings"],
                "text": chunk["text"],
                "word_count": chunk["word_count"],
                "sentence_unit_count": chunk["sentence_unit_count"],
                "threshold_mode": chunk["threshold_mode"],
                "similarity_threshold": chunk["similarity_threshold"],
                "percentile": chunk["percentile"]
            })

    return final_chunks



def build_parent_chunks(
    text: str,
    document_id: str,
    structural_chunk_size: int = 100
) -> list[dict]:
    """Build parent chunks from structural document groups."""

    if not isinstance(text, str):
        raise TypeError("Input text must be a string")

    if not isinstance(document_id, str):
        raise TypeError("Document ID must be a string")

    if not document_id.strip():
        raise ValueError("Document ID must not be empty")

    # Step 1: Extract structural chunks
    structural_chunks = structure_aware_chunking(
        text,
        chunk_size=structural_chunk_size
    )

    if not structural_chunks:
        return []

    # Step 2: Build structural groups
    groups = group_chunks_by_parent(
        structural_chunks
    )

    parent_chunks = []

    # Step 3: Build parent records
    for group in groups:

        parent_id = (
            f"{document_id}"
            f"-P{group['group_index']:03d}"
        )

        parent_chunks.append({
            "parent_id": parent_id,
            "document_id": document_id,
            "group_index": group["group_index"],
            "chunk_level": "parent",
            "parent_heading": group["parent_heading"],
            "section_headings": group["section_headings"],
            "text": group["text"],
            "word_count": group["word_count"]
        })

    return parent_chunks



def build_child_chunks(
    parent_chunks: list[dict],
    max_chunk_size: int = 100,
    min_chunk_size: int = 10,
    similarity_threshold: float = 0.25,
    threshold_mode: str = "dynamic",
    percentile: float = 20.0
) -> list[dict]:
    """Generate semantic child chunks from parent chunks."""

    if not isinstance(parent_chunks, list):
        raise TypeError("Parent chunks must be a list")

    if not parent_chunks:
        return []

    child_chunks = []
    seen_parent_ids = set()

    # Step 1: Process each parent independently
    for parent in parent_chunks:

        parent_id = parent["parent_id"]

        if parent_id in seen_parent_ids:
            raise ValueError(
                f"Duplicate parent ID: {parent_id}"
            )

        seen_parent_ids.add(parent_id)

        # Step 2: Generate semantic chunks
        semantic_chunks = semantic_chunking(
            parent["text"],
            similarity_threshold=similarity_threshold,
            max_chunk_size=max_chunk_size,
            min_chunk_size=min_chunk_size,
            threshold_mode=threshold_mode,
            percentile=percentile
        )

        # Step 3: Build child records
        for local_index, chunk in enumerate(
            semantic_chunks
        ):

            child_id = (
                f"{parent_id}"
                f"-C{local_index:03d}"
            )

            child_chunks.append({
                "child_id": child_id,
                "parent_id": parent_id,
                "document_id": parent["document_id"],
                "group_index": parent["group_index"],
                "chunk_index": len(child_chunks),
                "child_index": local_index,
                "chunk_level": "child",
                "chunking_strategy": "hierarchical_semantic",
                "parent_heading": parent["parent_heading"],
                "group_section_headings": (
                    parent["section_headings"].copy()
                ),
                "text": chunk["text"],
                "word_count": chunk["word_count"],
                "sentence_unit_count": (
                    chunk["sentence_unit_count"]
                ),
                "threshold_mode": chunk["threshold_mode"],
                "similarity_threshold": (
                    chunk["similarity_threshold"]
                ),
                "percentile": chunk["percentile"]
            })

    return child_chunks



def validate_parent_child_relationships(
    parent_chunks: list[dict],
    child_chunks: list[dict],
    max_child_size: int = 100
) -> dict:
    """Validate hierarchical parent-child relationships."""

    errors = []

    # Step 1: Check identifier uniqueness
    parent_ids = [
        parent["parent_id"]
        for parent in parent_chunks
    ]

    child_ids = [
        child["child_id"]
        for child in child_chunks
    ]

    duplicate_parents = (
        len(parent_ids) - len(set(parent_ids))
    )

    duplicate_children = (
        len(child_ids) - len(set(child_ids))
    )

    if duplicate_parents:
        errors.append("Duplicate parent IDs detected")

    if duplicate_children:
        errors.append("Duplicate child IDs detected")

    # Step 2: Build parent lookup
    parent_lookup = {
        parent["parent_id"]: parent
        for parent in parent_chunks
    }

    children_by_parent = {
        parent_id: []
        for parent_id in parent_lookup
    }

    orphan_children = 0

    # Step 3: Validate individual children
    for child in child_chunks:

        parent_id = child["parent_id"]
        child_id = child["child_id"]

        if parent_id not in parent_lookup:

            orphan_children += 1

            errors.append(
                f"Orphan child: {child_id}"
            )

            continue

        parent = parent_lookup[parent_id]

        children_by_parent[parent_id].append(child)

        expected_child_id = (
            f"{parent_id}"
            f"-C{child['child_index']:03d}"
        )

        if child_id != expected_child_id:

            errors.append(
                f"Invalid child ID: {child_id}"
            )

        if child["document_id"] != parent["document_id"]:

            errors.append(
                f"Document mismatch: {child_id}"
            )

        if child["group_index"] != parent["group_index"]:

            errors.append(
                f"Group index mismatch: {child_id}"
            )

        if child["parent_heading"] != parent["parent_heading"]:

            errors.append(
                f"Parent heading mismatch: {child_id}"
            )

        if (
            child["group_section_headings"]
            != parent["section_headings"]
        ):

            errors.append(
                f"Section metadata mismatch: {child_id}"
            )

        actual_word_count = len(
            child["text"].split()
        )

        if (
            actual_word_count != child["word_count"]
            or actual_word_count <= 0
            or actual_word_count > max_child_size
        ):

            errors.append(
                f"Invalid child size: {child_id}"
            )

    # Step 4: Validate each parent
    parents_without_children = 0
    content_mismatches = 0

    for parent in parent_chunks:

        parent_id = parent["parent_id"]

        children = children_by_parent[parent_id]

        if not children:

            parents_without_children += 1

            errors.append(
                f"Parent without children: {parent_id}"
            )

            continue

        # Validate local child indices
        actual_indices = [
            child["child_index"]
            for child in children
        ]

        expected_indices = list(
            range(len(children))
        )

        if actual_indices != expected_indices:

            errors.append(
                f"Invalid child order: {parent_id}"
            )

        # Reconstruct the parent content
        reconstructed_text = " ".join(
            child["text"]
            for child in children
        )

        normalized_parent = " ".join(
            parent["text"].split()
        )

        normalized_children = " ".join(
            reconstructed_text.split()
        )

        if normalized_parent != normalized_children:

            content_mismatches += 1

            errors.append(
                f"Content mismatch: {parent_id}"
            )

    # Step 5: Validate collection indices
    global_indices = [
        child["chunk_index"]
        for child in child_chunks
    ]

    indices_valid = (
        global_indices
        == list(range(len(child_chunks)))
    )

    if not indices_valid:
        errors.append("Invalid global chunk indices")

    # Step 6: Build validation report
    return {
        "total_parents": len(parent_chunks),
        "total_children": len(child_chunks),
        "duplicate_parent_ids": duplicate_parents,
        "duplicate_child_ids": duplicate_children,
        "orphan_children": orphan_children,
        "parents_without_children": parents_without_children,
        "content_mismatches": content_mismatches,
        "global_indices_valid": indices_valid,
        "total_errors": len(errors),
        "validation_passed": len(errors) == 0,
        "errors": errors
    }



def hierarchical_chunking(
    text: str,
    document_id: str,
    max_child_size: int = 100,
    min_child_size: int = 10,
    similarity_threshold: float = 0.25,
    threshold_mode: str = "dynamic",
    percentile: float = 20.0
) -> dict:
    """Execute the complete hierarchical chunking pipeline."""

    # Step 1: Generate parent chunks
    parents = build_parent_chunks(
        text,
        document_id,
        structural_chunk_size=max_child_size
    )

    # Step 2: Generate child chunks
    children = build_child_chunks(
        parents,
        max_chunk_size=max_child_size,
        min_chunk_size=min_child_size,
        similarity_threshold=similarity_threshold,
        threshold_mode=threshold_mode,
        percentile=percentile
    )

    # Step 3: Validate parent-child relationships
    validation = validate_parent_child_relationships(
        parents,
        children,
        max_child_size=max_child_size
    )

    if not validation["validation_passed"]:

        raise ValueError(
            f"Hierarchical validation failed for "
            f"{document_id}: {validation['errors']}"
        )

    # Step 4: Validate full document content
    normalized_original = " ".join(text.split())

    normalized_parents = " ".join(
        " ".join(
            parent["text"]
            for parent in parents
        ).split()
    )

    normalized_children = " ".join(
        " ".join(
            child["text"]
            for child in children
        ).split()
    )

    parent_content_preserved = (
        normalized_original == normalized_parents
    )

    child_content_preserved = (
        normalized_original == normalized_children
    )

    if not parent_content_preserved:

        raise ValueError(
            f"Parent content mismatch: {document_id}"
        )

    if not child_content_preserved:

        raise ValueError(
            f"Child content mismatch: {document_id}"
        )

    # Step 5: Calculate statistics
    parent_word_counts = [
        parent["word_count"]
        for parent in parents
    ]

    child_word_counts = [
        child["word_count"]
        for child in children
    ]

    statistics = {
        "original_words": len(text.split()),

        "total_parents": len(parents),

        "total_children": len(children),

        "total_parent_words": sum(
            parent_word_counts
        ),

        "total_child_words": sum(
            child_word_counts
        ),

        "average_parent_size": round(
            sum(parent_word_counts) / len(parents),
            2
        ) if parents else 0,

        "average_child_size": round(
            sum(child_word_counts) / len(children),
            2
        ) if children else 0,

        "minimum_parent_size": min(
            parent_word_counts,
            default=0
        ),

        "maximum_parent_size": max(
            parent_word_counts,
            default=0
        ),

        "minimum_child_size": min(
            child_word_counts,
            default=0
        ),

        "maximum_child_size": max(
            child_word_counts,
            default=0
        ),

        "average_children_per_parent": round(
            len(children) / len(parents),
            2
        ) if parents else 0,

        "children_below_minimum": sum(
            count < min_child_size
            for count in child_word_counts
        ),

        "children_above_maximum": sum(
            count > max_child_size
            for count in child_word_counts
        ),

        "parent_content_preserved": (
            parent_content_preserved
        ),

        "child_content_preserved": (
            child_content_preserved
        )
    }

    # Step 6: Return unified result
    return {
        "document_id": document_id,

        "chunking_strategy": "hierarchical_semantic",

        "configuration": {
            "max_child_size": max_child_size,
            "min_child_size": min_child_size,
            "similarity_threshold": similarity_threshold,
            "threshold_mode": threshold_mode,
            "percentile": percentile
        },

        "parents": parents,

        "children": children,

        "validation": validation,

        "statistics": statistics
    }
