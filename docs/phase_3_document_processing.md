
# Phase 3 - Document Processing and Advanced Chunking

## Overview

Phase 3 implements the document processing, advanced chunking,
hierarchical context management, metadata propagation, citation
tracking, and dataset validation components of KnowBridge AI.

The objective is to transform enterprise documents into structured,
traceable, and validated retrieval-ready chunks.

## Dataset

- Company: NovaTech Solutions (synthetic)
- Dataset version: 2.1
- Total documents: 260
- Departments: 10
- Cleaned words: 38,023

### Supported File Formats

| Format | Documents |
|--------|----------:|
| PDF    | 92        |
| DOCX   | 88        |
| TXT    | 80        |
| Total  | 260       |

### Document Status

| Status      | Documents |
|-------------|----------:|
| Active      | 237       |
| Archived    | 3         |
| Unspecified | 20        |

Historical documents are retained to support future temporal
retrieval and version-aware question answering.

## Document Processing

The preprocessing pipeline includes:

- Unicode normalization
- Whitespace normalization
- Control character removal
- Removal of selected page artifacts
- Document metadata extraction
- Page-level PDF text processing
- Document statistics generation
- JSON serialization

Original PDF page numbering is preserved, including pages
that become empty after preprocessing.

## Chunking Strategies

The project implements multiple chunking strategies:

1. Fixed-size chunking
2. Sliding window chunking
3. Recursive chunking
4. Structure-aware chunking
5. Semantic chunking
6. Dynamic semantic thresholding
7. Structure-aware semantic chunking
8. Hierarchical parent-child semantic chunking

The current dataset uses hierarchical semantic chunking
as its baseline configuration.

## Embedding Model

- Model: sentence-transformers/all-MiniLM-L6-v2
- Embedding dimensions: 384
- Normalized embeddings: Yes
- Execution environment: CPU
- Similarity metric: Cosine similarity

The embedding model is cached within the Python process
to avoid unnecessary repeated initialization.

## Hierarchical Architecture

The hierarchical architecture separates retrieval units
from context expansion units.

### Parent Chunks

Parent chunks preserve larger structural sections and
provide expanded context during retrieval.

### Child Chunks

Child chunks represent smaller semantic retrieval units.

Each child maintains a reference to its corresponding
parent chunk.

### Identifier Convention

Example parent ID:

HR-201-P006

Example child ID:

HR-201-P006-C001

The system supports parent context expansion and
deduplication when multiple retrieved children reference
the same parent.

## Current Chunking Configuration

| Parameter            | Value   |
|----------------------|---------|
| Maximum child size   | 100     |
| Minimum child size   | 10      |
| Threshold mode       | Dynamic |
| Similarity threshold | 0.25    |
| Dynamic percentile   | 20      |

Chunk sizes are measured in words rather than tokens.

The minimum child size is a soft constraint.
The maximum child size is a hard constraint.

## Metadata Propagation

Parent and child chunks inherit document metadata, including:

- Document ID
- Policy ID
- Document title
- Department
- Document type
- Source file
- File format
- Version
- Status
- Effective date
- Expiry date
- Access level
- Document owner

Missing metadata values are preserved rather than invented.

## Citation Tracking

The citation tracking system supports:

- Document-level word offsets
- Parent-level word offsets
- Child-level word offsets
- Local and global child offsets
- PDF page-level citations
- Multi-page citations
- Page-specific word spans
- Document-level citations for DOCX and TXT

All word ranges use zero-based indexing with an exclusive
end offset.

Empty PDF pages are excluded from citation references.

Citation offsets refer to processed text, not original
PDF character coordinates.

## Validation Architecture

The validation layer checks:

- Unique document and chunk identifiers
- Parent-child relationships
- Cross-document reference integrity
- Complete processed-text preservation
- Child size constraints
- Metadata consistency
- Citation consistency
- Page references
- Word offset alignment
- Dataset statistics
- Saved file integrity

## Automated Testing

| Test suite                      | Passed | Failed |
|---------------------------------|-------:|-------:|
| Hierarchical validation         | 14     | 0      |
| Metadata validation             | 15     | 0      |
| Citation validation and edges   | 25     | 0      |
| Multi-format pipeline testing   | 7      | 0      |
| Total                           | 61     | 0      |

Full dataset validation was also completed successfully
across all 260 documents.

These results measure software correctness for the
implemented test cases, not end-to-end RAG accuracy.

## Full Dataset Results

| Metric                     | Result |
|----------------------------|-------:|
| Processed documents        | 260    |
| Validated documents        | 260    |
| Failed documents           | 0      |
| Parent chunks              | 870    |
| Child chunks               | 1601   |
| Total chunks               | 2471   |
| Unique parent IDs          | 870    |
| Unique child IDs           | 1601   |
| Original cleaned words     | 38023  |
| Parent words               | 38023  |
| Child words                | 38023  |
| Global validation errors   | 0      |

## Chunk Size Analytics

| Metric       | Parents | Children |
|--------------|--------:|---------:|
| Minimum size | 2       | 2        |
| Maximum size | 198     | 96       |
| Average size | 43.70   | 23.75    |
| Median size  | 18      | 16       |

### Child Size Distribution

| Size range      | Count | Percentage |
|-----------------|------:|-----------:|
| 1-9 words       | 261   | 16.30%     |
| 10-19 words     | 752   | 46.97%     |
| 20-39 words     | 306   | 19.11%     |
| 40-59 words     | 156   | 9.74%      |
| 60-79 words     | 106   | 6.62%      |
| 80-100 words    | 20    | 1.25%      |
| Above 100 words | 0     | 0.00%      |

### Hierarchical Statistics

- Average children per parent: 1.84
- Minimum children per parent: 1
- Maximum children per parent: 5
- Parents with a single child: 531

## Citation Statistics

| Citation type            | Count |
|--------------------------|------:|
| Page-level citations     | 907   |
| Document-level citations | 1564  |
| Total citations          | 2471  |

Multi-page citations: 161.

## Access Level Distribution

- All Employees: 443 child chunks
- Department-restricted: 1158 child chunks

Access metadata is preserved throughout the pipeline.

Authorization enforcement will be implemented in the
retrieval layer in a later phase.

## Performance

A representative full dataset processing run produced:

- Model loading time: 1.4511 seconds
- Dataset processing time: 12.0718 seconds
- Average document processing time: 46.4 milliseconds
- Processing device: CPU

These measurements are specific to the development
environment and current synthetic dataset.

## Persistence

The processed dataset is stored locally in:

data/processed/

Generated files:

| File                     | Size (MiB) |
|--------------------------|-----------:|
| parent_chunks.json       | 1.8909     |
| child_chunks.json        | 3.8634     |
| chunked_dataset.json     | 7.5576     |
| chunking_report.json     | 0.1883     |
| Total                    | 13.5003    |

The storage layer uses temporary files and JSON read-back
verification to reduce the risk of corrupted output.

Saved files are validated against the complete dataset
snapshot before downstream processing.

## Core Modules

| Module                     | Responsibility                  |
|----------------------------|---------------------------------|
| text_processor.py          | Text preprocessing              |
| document_processor.py      | Document processing             |
| chunking_engine.py         | Advanced chunking strategies    |
| embedding_service.py       | Embedding and similarity        |
| context_expansion.py       | Parent context expansion        |
| chunk_metadata.py          | Metadata propagation             |
| citation_tracker.py        | Citation generation             |
| chunking_pipeline.py       | Unified processing pipeline     |
| dataset_chunk_validator.py | Global dataset validation       |
| chunk_storage.py           | Dataset persistence             |

## Reproduce Dataset Chunking

Run the following command after generating the processed
document dataset:

    python -m scripts.process_dataset_chunks

To validate and analyze the saved chunk dataset:

    python -m scripts.analyze_chunked_dataset

## Known Limitations and Future Improvements

1. The dataset is synthetic and relatively small.
2. 261 child chunks contain fewer than 10 words.
3. 1013 child chunks contain fewer than 20 words.
4. 531 parents contain only one child.
5. Chunk sizes are currently word-based, not token-based.
6. PDF extraction accuracy has not been independently
   evaluated against the original page layout.
7. Access metadata is preserved but authorization
   enforcement is not yet implemented.
8. Source fingerprinting and incremental indexing
   are not yet implemented.
9. Multi-file persistence is not transactional.
10. End-to-end retrieval and generation quality has
    not yet been comprehensively evaluated.

## Planned Retrieval Evaluation

The current hierarchical chunking configuration will
serve as a baseline for future retrieval experiments.

The planned evaluation includes 300 questions covering:

- Direct factual retrieval
- Paraphrased questions
- Multi-hop reasoning
- Cross-document reasoning
- Historical and conflicting policies
- Unanswerable questions
- Access-controlled information
- Ambiguous questions

Development and held-out evaluation sets will be separated
to reduce evaluation bias.

Alternative chunking configurations will be compared using
retrieval quality, evidence coverage, citation accuracy,
context efficiency, and latency metrics.

## Next Phase

Phase 4 - Embeddings and Vector Database Indexing

The next phase will transform validated child chunks into
vector representations and build the retrieval foundation
for KnowBridge AI.
