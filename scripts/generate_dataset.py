
from pathlib import Path
import json
import random
from scripts.business_knowledge import BUSINESS_KNOWLEDGE, HISTORICAL_POLICIES
from scripts.content_enrichment import CONTENT_ENRICHMENT
from docx import Document
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from xml.sax.saxutils import escape

# Reproducibility
random.seed(42)

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"

# Company information
COMPANY_NAME = "NovaTech Solutions"
DATASET_VERSION = "2.0"

# Dataset configuration
TARGET_DOCUMENTS = 250

DEPARTMENTS = {
    "hr": "Human Resources",
    "it": "Information Technology",
    "finance": "Finance",
    "operations": "Operations",
    "legal": "Legal",
    "administration": "Administration",
    "customer_support": "Customer Support",
    "sales": "Sales",
    "engineering": "Engineering",
    "compliance": "Compliance"
}

SUPPORTED_FORMATS = [".pdf", ".docx", ".txt"]


DOCUMENT_TOPICS = {
    "hr": [
        "Employee Compensation",
        "Flexible Working Hours",
        "Parental Leave",
        "Employee Training",
        "Promotion Guidelines"
    ],
    "it": [
        "Network Access",
        "Cloud Infrastructure",
        "Disaster Recovery",
        "Data Backup",
        "Device Management"
    ],
    "finance": [
        "Invoice Processing",
        "Financial Reporting",
        "Payment Approval",
        "Annual Budget Planning",
        "Vendor Payments"
    ],
    "operations": [
        "Quality Assurance",
        "Inventory Management",
        "Process Improvement",
        "Supply Chain Management",
        "Operational Risk"
    ],
    "legal": [
        "Contract Management",
        "Intellectual Property",
        "Non-Disclosure Agreements",
        "Contract Termination",
        "Dispute Resolution"
    ],
    "administration": [
        "Facility Management",
        "Visitor Registration",
        "Meeting Room Booking",
        "Office Equipment",
        "Workplace Safety"
    ],
    "customer_support": [
        "Customer Complaint Handling",
        "Refund Procedures",
        "Service Level Agreements",
        "Ticket Escalation",
        "Customer Satisfaction"
    ],
    "sales": [
        "Product Pricing",
        "Sales Commission",
        "Lead Qualification",
        "Customer Acquisition",
        "Discount Approval"
    ],
    "engineering": [
        "System Architecture",
        "Software Development Lifecycle",
        "Code Review Standards",
        "API Documentation",
        "Release Management"
    ],
    "compliance": [
        "Internal Audit",
        "Risk Assessment",
        "Regulatory Compliance",
        "Incident Reporting",
        "Third-Party Risk Management"
    ]
}


DOCUMENT_TYPES = {
    "policy": {
        "name": "Policy",
        "sections": [
            "Purpose",
            "Scope",
            "Policy Requirements",
            "Roles and Responsibilities",
            "Exceptions",
            "Compliance"
        ]
    },
    "procedure": {
        "name": "Procedure",
        "sections": [
            "Objective",
            "Prerequisites",
            "Step-by-Step Instructions",
            "Approval Process",
            "Exception Handling",
            "Escalation"
        ]
    },
    "guidelines": {
        "name": "Guidelines",
        "sections": [
            "Overview",
            "Recommended Practices",
            "Requirements",
            "Common Mistakes",
            "Examples"
        ]
    },
    "faq": {
        "name": "FAQ",
        "sections": [
            "General Questions",
            "Eligibility Questions",
            "Process Questions",
            "Troubleshooting Questions"
        ]
    },
    "reference_guide": {
        "name": "Reference Guide",
        "sections": [
            "Introduction",
            "Definitions",
            "Specifications",
            "Reference Tables",
            "Use Cases",
            "Related Documents"
        ]
    }
}

DEPARTMENT_PREFIXES = {
    "hr": "HR",
    "it": "IT",
    "finance": "FIN",
    "operations": "OPS",
    "legal": "LEG",
    "administration": "ADM",
    "customer_support": "CS",
    "sales": "SAL",
    "engineering": "ENG",
    "compliance": "CMP"
}

def validate_business_knowledge():
    """Validate business knowledge before document generation."""

    errors = []
    total_rules = 0

    for department, topics in DOCUMENT_TOPICS.items():

        department_knowledge = BUSINESS_KNOWLEDGE.get(
            department, {}
        )

        for topic in topics:

            if topic not in department_knowledge:
                errors.append(
                    f"Missing topic: {department}/{topic}"
                )
                continue

            knowledge = department_knowledge[topic]

            for field in ["owner", "access_level", "rules"]:

                if not knowledge.get(field):
                    errors.append(
                        f"Missing {field}: {department}/{topic}"
                    )

            rules = knowledge.get("rules", [])

            if len(rules) < 4:
                errors.append(
                    f"Insufficient rules: {department}/{topic}"
                )

            total_rules += len(rules)

    print("=" * 50)
    print("Business Knowledge Validation")

    print(f"Total business rules: {total_rules}")
    print(f"Validation errors: {len(errors)}")

    if errors:
        for error in errors:
            print(f"[ERROR] {error}")

        return False

    print("[SUCCESS] Business knowledge validation passed")

    return True


def get_versioned_knowledge(department, topic, historical=False):
    """Return business knowledge for the requested document version."""

    knowledge = BUSINESS_KNOWLEDGE[department][topic].copy()

    historical_policy = HISTORICAL_POLICIES.get(
        department, {}
    ).get(topic)

    if historical:

        if historical_policy is None:
            raise ValueError(
                f"No historical policy for {department}/{topic}"
            )

        knowledge.update(historical_policy)

    else:

        knowledge.update({
            "version": "2.0" if historical_policy else "1.0",
            "effective_date": "January 1, 2026",
            "expiry_date": None,
            "status": "Active"
        })

    return knowledge


def generate_document_body(topic, document_type, knowledge):
    """Generate content based on the document type."""

    rules = knowledge["rules"]
    owner = knowledge["owner"]

    if document_type == "policy":

        return [
            "1. Purpose",
            f"Define the official requirements for {topic.lower()}.",
            "",
            "2. Policy Requirements",
            *[
                f"{i}. {rule}"
                for i, rule in enumerate(rules, start=1)
            ],
            "",
            "3. Responsibilities",
            f"Policy owner: {owner}."
        ]

    elif document_type == "procedure":

        return [
            "1. Objective",
            f"Ensure correct implementation of {topic.lower()}.",
            "",
            "2. Procedure and Requirements",
            *[
                f"Requirement {i}: {rule}"
                for i, rule in enumerate(rules, start=1)
            ],
            "",
            "3. Escalation",
            f"Contact the {owner} for unresolved issues."
        ]

    elif document_type == "guidelines":

        return [
            "1. Overview",
            f"Recommended practices for {topic.lower()}.",
            "",
            "2. Guidelines",
            *[f"- {rule}" for rule in rules],
            "",
            "3. Support",
            f"Consult the {owner} for clarification."
        ]

    elif document_type == "faq":

        content = [
            "1. Frequently Asked Questions",
            "",
            f"Q: What are the requirements for {topic.lower()}?",
            "A:"
        ]

        for rule in rules:
            content.append(f"- {rule}")

        content.extend([
            "",
            "Q: Who is responsible for this topic?",
            f"A: {owner}.",
            "",
            "Q: Who can access this document?",
            f"A: {knowledge['access_level']}."
        ])

        return content

    elif document_type == "reference_guide":

        return [
            "1. Introduction",
            f"Reference information for {topic.lower()}.",
            "",
            "2. Reference Requirements",
            "Reference ID | Requirement",
            *[
                f"REF-{i:03d} | {rule}"
                for i, rule in enumerate(rules, start=1)
            ],
            "",
            "3. Document Owner",
            owner
        ]

    else:
        raise ValueError(
            f"Unsupported document type: {document_type}"
        )



def generate_enriched_content(
    department,
    topic,
    document_type,
    historical=False
):
    """Generate additional topic-specific content."""

    # Prevent current information from entering archived documents
    if historical:
        return []

    enrichment = CONTENT_ENRICHMENT.get(
        department, {}
    ).get(topic, {})

    section_mapping = {
        "policy": ["exceptions", "related_documents"],
        "procedure": ["workflow", "exceptions"],
        "guidelines": ["examples", "exceptions"],
        "faq": ["examples", "exceptions"],
        "reference_guide": ["examples", "related_documents"]
    }

    section_titles = {
        "examples": "Practical Examples",
        "exceptions": "Exceptions and Special Cases",
        "workflow": "Operational Workflow",
        "related_documents": "Related Documents"
    }

    content = []

    for section in section_mapping.get(document_type, []):

        items = enrichment.get(section, [])

        if not items:
            continue

        content.extend([
            "",
            section_titles[section]
        ])

        for index, item in enumerate(items, start=1):
            content.append(f"{index}. {item}")

    return content


def generate_document_content(
    department,
    topic,
    document_type,
    document_number,
    historical=False
):
    """Generate structured and versioned document content."""

    knowledge = get_versioned_knowledge(
        department,
        topic,
        historical=historical
    )

    type_config = DOCUMENT_TYPES[document_type]
    prefix = DEPARTMENT_PREFIXES[department]

    document_id = f"{prefix}-{document_number:03d}"
    title = f"{topic} {type_config['name']}"

    policy_id = (
        f"{prefix}-"
        f"{topic.upper().replace(' ', '-')}"
    )

    content = [
        COMPANY_NAME,
        title,
        "",
        f"Document ID: {document_id}",
        f"Policy ID: {policy_id}",
        f"Department: {DEPARTMENTS[department]}",
        f"Document Type: {type_config['name']}",
        f"Version: {knowledge['version']}",
        f"Status: {knowledge['status']}",
        f"Effective Date: {knowledge['effective_date']}",
        f"Expiry Date: {knowledge['expiry_date'] or 'None'}",
        f"Access Level: {knowledge['access_level']}",
        f"Document Owner: {knowledge['owner']}",
        ""
    ]

    body = generate_document_body(
        topic,
        document_type,
        knowledge
    )

    content.extend(body)
        # Add topic-specific enriched content
    enriched_content = generate_enriched_content(
        department,
        topic,
        document_type,
        historical=historical
    )

    content.extend(enriched_content)

    content.extend([
        "",
        "Synthetic document for educational use."
    ])

    return "\n".join(content)


def save_txt(content, file_path):
    """Save generated content as a TXT document."""

    file_path.parent.mkdir(parents=True, exist_ok=True)

    file_path.write_text(
        content,
        encoding="utf-8"
    )


def save_docx(content, file_path):
    """Save generated content as a Word document."""

    file_path.parent.mkdir(parents=True, exist_ok=True)

    document = Document()

    lines = content.splitlines()

    for index, line in enumerate(lines):

        if index == 0:
            document.add_heading(line, level=1)

        elif index == 1:
            document.add_heading(line, level=2)

        elif line.startswith(("1. ", "2. ", "3. ")) and not line.endswith("."):
            document.add_heading(line, level=3)

        else:
            document.add_paragraph(line)

    document.save(file_path)


def save_pdf(content, file_path):
    """Save generated content as a formatted PDF."""

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    document = SimpleDocTemplate(
        str(file_path),
        pagesize=A4,
        rightMargin=50,
        leftMargin=50,
        topMargin=50,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()
    elements = []

    for index, line in enumerate(content.splitlines()):

        if not line.strip():
            elements.append(Spacer(1, 10))
            continue

        if index == 0:
            style = styles["Title"]

        elif index == 1:
            style = styles["Heading1"]

        elif line.startswith(("1. ", "2. ", "3. ")) and not line.endswith("."):
            style = styles["Heading2"]

        else:
            style = styles["BodyText"]

        elements.append(
            Paragraph(escape(line), style)
        )

        elements.append(Spacer(1, 6))

    document.build(elements)


def validate_content_enrichment():
    """Validate enrichment coverage and structure."""

    required_fields = [
        "examples",
        "exceptions",
        "workflow",
        "related_documents"
    ]

    errors = []
    total_topics = 0
    total_items = 0

    for department, topics in BUSINESS_KNOWLEDGE.items():

        for topic in topics:

            total_topics += 1

            enrichment = CONTENT_ENRICHMENT.get(
                department, {}
            ).get(topic)

            if not enrichment:
                errors.append(
                    f"Missing enrichment: {department}/{topic}"
                )
                continue

            for field in required_fields:

                items = enrichment.get(field)

                if not isinstance(items, list) or not items:
                    errors.append(
                        f"Missing or invalid {field}: "
                        f"{department}/{topic}"
                    )
                    continue

                if any(
                    not isinstance(item, str) or not item.strip()
                    for item in items
                ):
                    errors.append(
                        f"Invalid content: {department}/{topic}/{field}"
                    )

                total_items += len(items)

    for department, topics in CONTENT_ENRICHMENT.items():
        for topic in topics:
            if topic not in BUSINESS_KNOWLEDGE.get(department, {}):
                errors.append(
                    f"Unknown topic: {department}/{topic}"
                )

    print("=" * 50)
    print("Content Enrichment Validation")
    print(f"Topics checked: {total_topics}")
    print(f"Total enrichment items: {total_items}")
    print(f"Validation errors: {len(errors)}")

    if errors:
        for error in errors:
            print(f"[ERROR] {error}")

        return False

    print("[SUCCESS] Content enrichment validation passed")

    return True




def generate_expanded_dataset(dry_run=True):
    """Generate and validate the expanded enterprise dataset."""

    writers = {
        ".txt": save_txt,
        ".docx": save_docx,
        ".pdf": save_pdf
    }

    document_plan = []

    department_counters = {
        department: 101
        for department in DEPARTMENTS
    }

    # Calculate target document counts
    historical_count = sum(
        len(topics)
        for topics in HISTORICAL_POLICIES.values()
    )

    existing_count = 20

    active_target = (
        TARGET_DOCUMENTS
        - existing_count
        - historical_count
    )

    # Validate original dataset count
    actual_existing_count = sum(
        1 for path in DATA_DIR.rglob("*")
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_FORMATS
    )

    if actual_existing_count != existing_count:
        raise ValueError(
            f"Expected {existing_count} original documents, "
            f"but found {actual_existing_count}"
        )

    # Prepare active document candidates
    active_candidates = []

    for document_type in DOCUMENT_TYPES:
        for department, topics in DOCUMENT_TOPICS.items():
            for topic in topics:
                active_candidates.append(
                    (department, topic, document_type, False)
                )

    document_plan.extend(
        active_candidates[:active_target]
    )

    # Prepare historical documents
    for department, topics in HISTORICAL_POLICIES.items():
        for topic in topics:
            document_plan.append(
                (department, topic, "policy", True)
            )

    # Validate planned document count
    if existing_count + len(document_plan) != TARGET_DOCUMENTS:
        raise ValueError(
            "Planned document count does not match target"
        )

    # Initialize validation variables
    generated = 0

    planned_paths = set()
    planned_documents = []

    department_distribution = {}
    format_distribution = {}
    type_distribution = {}

    # Prepare and validate all documents
    for department, topic, document_type, historical in document_plan:

        document_number = department_counters[department]

        department_counters[department] += 1

        # Select document format
        extension = SUPPORTED_FORMATS[
            generated % len(SUPPORTED_FORMATS)
        ]

        # Generate file name
        slug = (
            topic.lower()
            .replace(" ", "_")
            .replace("-", "_")
        )

        suffix = "_archived" if historical else "_active"

        file_name = (
            f"{slug}_{document_type}{suffix}{extension}"
        )

        file_path = DATA_DIR / department / file_name

        # Validate duplicate paths
        if file_path in planned_paths:
            raise ValueError(
                f"Duplicate planned file: {file_path}"
            )

        # Prevent overwriting existing documents
        if file_path.exists():
            raise FileExistsError(
                f"Existing file conflict: {file_path}"
            )

        planned_paths.add(file_path)

        # Update department distribution
        department_distribution[department] = (
            department_distribution.get(department, 0) + 1
        )

        # Update format distribution
        format_distribution[extension] = (
            format_distribution.get(extension, 0) + 1
        )

        # Update document type distribution
        type_distribution[document_type] = (
            type_distribution.get(document_type, 0) + 1
        )

        # Generate document content
        content = generate_document_content(
            department,
            topic,
            document_type,
            document_number,
            historical=historical
        )

        # Validate document content
        if not content.strip():
            raise ValueError(
                f"Empty document content: {file_path}"
            )

        # Store validated document
        planned_documents.append(
            (extension, file_path, content)
        )

        generated += 1

    # Validate department coverage
    if set(department_distribution) != set(DEPARTMENTS):
        raise ValueError(
            "Not all departments are represented"
        )

    # Validate format coverage
    if set(format_distribution) != set(SUPPORTED_FORMATS):
        raise ValueError(
            "Not all document formats are represented"
        )

    # Validate document type coverage
    if set(type_distribution) != set(DOCUMENT_TYPES):
        raise ValueError(
            "Not all document types are represented"
        )

    # Save files only after all planned documents pass validation
    if not dry_run:

        for extension, file_path, content in planned_documents:

            if file_path.exists():
                raise FileExistsError(
                    f"Document already exists: {file_path}"
                )

            writers[extension](content, file_path)

    # Validate actual dataset count
    actual_existing_count = sum(
        1 for path in DATA_DIR.rglob("*")
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_FORMATS
    )

    expected_existing_count = (
        existing_count if dry_run
        else existing_count + generated
    )

    if actual_existing_count != expected_existing_count:
        raise ValueError(
            f"Unexpected document count: {actual_existing_count}"
        )

    # Print generation summary
    print("=" * 60)
    print("Dataset Generation Summary")
    print(f"Dry run: {dry_run}")
    print(f"Original documents: {existing_count}")
    print(f"New active documents: {active_target}")
    print(f"Historical documents: {historical_count}")
    print(f"New documents planned: {generated}")
    print(f"Expected total: {existing_count + generated}")

    # Print department distribution
    print("\nDepartment Distribution:")

    for department, count in department_distribution.items():
        print(f"{department}: {count}")

    # Print format distribution
    print("\nFormat Distribution:")

    for extension, count in format_distribution.items():
        print(f"{extension}: {count}")

    # Print document type distribution
    print("\nDocument Type Distribution:")

    for document_type, count in type_distribution.items():
        print(f"{document_type}: {count}")

    # Print final validation results
    print("\nUnique planned paths:", len(planned_paths))
    print("Actual documents on disk:", actual_existing_count)

    print("[SUCCESS] Dataset validation passed")


if __name__ == "__main__":

    print(f"Company: {COMPANY_NAME}")
    print(f"Dataset version: {DATASET_VERSION}")
    print(f"Dataset directory: {DATA_DIR}")
    print(f"Target documents: {TARGET_DOCUMENTS}")
    print(f"Total departments: {len(DEPARTMENTS)}")

    print("-" * 50)

    for folder, department in DEPARTMENTS.items():

        department_path = DATA_DIR / folder

        status = "READY" if department_path.is_dir() else "MISSING"

        print(f"[{status}] {department}")

    print("=" * 50)
    print("Document Topics Summary")

    for department, topics in DOCUMENT_TOPICS.items():
        print(f"{department}: {len(topics)} topics")

    total_topics = sum(
        len(topics) for topics in DOCUMENT_TOPICS.values()
    )

    print(f"Total topics: {total_topics}")

    print("=" * 50)
    print("Document Types Summary")

    for key, document_type in DOCUMENT_TYPES.items():
        print(
            f"{document_type['name']}: "
            f"{len(document_type['sections'])} sections"
        )

    print(f"Total document types: {len(DOCUMENT_TYPES)}")    
    
    if not validate_business_knowledge():
        raise SystemExit(1)

    print("=" * 50)
    print("Sample Generated Document")
    print("=" * 50)

    sample = generate_document_content(
        department="hr",
        topic="Employee Training",
        document_type="policy",
        document_number=101
    )

    print(sample)