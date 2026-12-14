
# KnowBridge AI - Enterprise Knowledge Dataset

## Overview

This dataset represents the internal enterprise knowledge
base of NovaTech Solutions, a fictional organization.

It is designed to support the development and evaluation
of advanced and agentic Retrieval-Augmented Generation
(RAG) systems.

## Dataset Statistics

| Metric | Value |
|---|---:|
| Dataset Version | 2.1 |
| Total Documents | 260 |
| Departments | 10 |
| Business Topics | 50 |
| Core Business Rules | 200 |
| Document Formats | 3 |
| Generated Document Types | 6 |
| Total Words | 39,318 |
| Total Characters | 284,888 |
| Average Words per Document | 151.22 |
| Maximum Words per Document | 837 |
| PDF Documents | 92 |
| DOCX Documents | 88 |
| TXT Documents | 80 |
| Total PDF Pages | 194 |
| Multi-page PDFs | 81 |
| Maximum PDF Pages | 7 |
| Department Handbooks | 10 |
| Active Documents | 237 |
| Archived Documents | 3 |
| Documents with Unspecified Status | 20 |

## Departments

| Department | Documents |
|---|---:|
| Human Resources | 34 |
| Information Technology | 31 |
| Finance | 29 |
| Operations | 29 |
| Legal | 28 |
| Administration | 25 |
| Customer Support | 21 |
| Sales | 21 |
| Engineering | 21 |
| Compliance | 21 |

## Document Types

- Policies
- Procedures
- Guidelines
- Frequently Asked Questions (FAQs)
- Reference Guides
- Department Handbooks

## Dataset Features

- Multiple document formats
- Department-specific business knowledge
- Document versioning
- Historical and active policies
- Effective and expiry dates
- Role-specific access levels
- Business rules and approval workflows
- Practical examples
- Exceptions and special cases
- Cross-document references
- Multi-page documents
- Hierarchical document sections
- Short and long document diversity

## Department Handbooks

The dataset includes ten department-level handbooks
that consolidate existing business knowledge into
larger structured documents.

These documents contain:

- Executive summaries
- Tables of contents
- Hierarchical sections and subsections
- Business requirements
- Operational workflows
- Practical examples
- Exceptions and special cases
- Related document references
- Document governance information

They are designed to support the evaluation of
different document processing and chunking strategies.

## Metadata

The metadata.json file contains:

- Document ID
- Policy ID
- Title
- Department
- Document Type
- File Name
- File Type
- File Path
- Version
- Status
- Effective Date
- Expiry Date
- Access Level
- Document Owner
- Character Count

## Quality Validation

| Validation Check | Result |
|---|---|
| Successfully Loaded Documents | 260/260 |
| Failed Documents | 0 |
| Empty Documents | 0 |
| Exact Duplicate Documents | 0 |
| Unique Document IDs | 260 |
| Duplicate Document IDs | 0 |
| Metadata Validation Errors | 0 |
| Historical Policy Linkage | Passed |

## Intended RAG Use Cases

- Semantic Search
- Hybrid Search
- Metadata Filtering
- Temporal Retrieval
- Role-Based Access Control
- Multi-Document Question Answering
- Source Citation
- Recursive Chunking
- Semantic Chunking
- Hierarchical Chunking
- Parent-Child Retrieval
- Agentic Retrieval
- Retrieval Evaluation

These are intended system capabilities and evaluation
scenarios, not necessarily implemented features.

## Current Limitations

- The dataset is entirely synthetic.
- Twenty original documents have incomplete
  versioning metadata.
- Twenty-one documents contain fewer than 100 words.
- Most documents remain relatively short.
- Semantic consistency requires further validation.
- Exact duplicate checks do not detect semantic
  duplication.
- Department handbooks intentionally consolidate
  information from existing business documents.

## Disclaimer

All documents, policies, business rules, and
organizational information are fictional and intended
exclusively for educational and research purposes.
