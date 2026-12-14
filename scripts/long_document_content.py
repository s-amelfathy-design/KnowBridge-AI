
from scripts.business_knowledge import BUSINESS_KNOWLEDGE
from scripts.content_enrichment import CONTENT_ENRICHMENT


LONG_DOCUMENT_CONFIG = {
    "hr": {
        "title": "Employee Handbook",
        "document_id": "HR-201",
        "owner": "Human Resources Director",
        "access_level": "HR Only"
    },
    "it": {
        "title": "IT Security and Infrastructure Manual",
        "document_id": "IT-201",
        "owner": "IT Director",
        "access_level": "IT Only"
    },
    "finance": {
        "title": "Financial Management Handbook",
        "document_id": "FIN-201",
        "owner": "Finance Director",
        "access_level": "Finance Only"
    },
    "operations": {
        "title": "Standard Operating Procedures Manual",
        "document_id": "OPS-201",
        "owner": "Operations Director",
        "access_level": "Operations Only"
    },
    "legal": {
        "title": "Corporate Legal Handbook",
        "document_id": "LEG-201",
        "owner": "Legal Director",
        "access_level": "Legal Only"
    },
    "administration": {
        "title": "Office Administration Manual",
        "document_id": "ADM-201",
        "owner": "Administration Director",
        "access_level": "Administration Only"
    },
    "customer_support": {
        "title": "Customer Service Playbook",
        "document_id": "CS-201",
        "owner": "Customer Support Director",
        "access_level": "Customer Support Only"
    },
    "sales": {
        "title": "Sales Operations Handbook",
        "document_id": "SAL-201",
        "owner": "Sales Director",
        "access_level": "Sales Only"
    },
    "engineering": {
        "title": "Software Engineering Handbook",
        "document_id": "ENG-201",
        "owner": "Engineering Director",
        "access_level": "Engineering Only"
    },
    "compliance": {
        "title": "Corporate Compliance Manual",
        "document_id": "CMP-201",
        "owner": "Compliance Director",
        "access_level": "Compliance Only"
    }
}


def build_topic_section(department, topic, section_number):
    """Build a detailed section using existing business knowledge."""

    knowledge = BUSINESS_KNOWLEDGE[department][topic]

    enrichment = CONTENT_ENRICHMENT[department][topic]

    content = [
        "",
        f"{section_number}. {topic}",
        "",
        f"{section_number}.1 Purpose and Scope",
        f"This section defines the organizational requirements "
        f"and operational procedures for {topic.lower()}.",
        f"Responsible owner: {knowledge['owner']}.",
        f"Source access level: {knowledge['access_level']}.",
        "",
        f"{section_number}.2 Business Requirements"
    ]

    for index, rule in enumerate(knowledge["rules"], start=1):
        content.append(f"{index}. {rule}")

    sections = [
        ("workflow", "Operational Procedures"),
        ("examples", "Practical Examples and Scenarios"),
        ("exceptions", "Exceptions and Special Cases"),
        ("related_documents", "Related Business Documents")
    ]

    for subsection, (key, title) in enumerate(sections, start=3):

        content.extend([
            "",
            f"{section_number}.{subsection} {title}"
        ])

        for index, item in enumerate(
            enrichment.get(key, []),
            start=1
        ):
            content.append(f"{index}. {item}")

    return content


def build_long_document_content(department):
    """Build a consolidated department handbook."""

    config = LONG_DOCUMENT_CONFIG[department]

    topics = BUSINESS_KNOWLEDGE[department]

    department_name = department.replace("_", " ").title()

    content = [
        "NovaTech Solutions",
        config["title"],
        "",
        f"Document ID: {config['document_id']}",
        f"Policy ID: {config['document_id']}-HANDBOOK",
        f"Department: {department_name}",
        "Document Type: Handbook",
        "Version: 1.0",
        "Status: Active",
        "Effective Date: January 1, 2026",
        "Expiry Date: None",
        f"Access Level: {config['access_level']}",
        f"Document Owner: {config['owner']}",
        "",
        "Executive Summary",
        f"This handbook consolidates the current business "
        f"requirements, procedures, practical examples, "
        f"and operational guidance for the "
        f"{department_name} department.",
        "",
        "Table of Contents"
    ]

    for index, topic in enumerate(topics, start=1):
        content.append(f"{index}. {topic}")

    for index, topic in enumerate(topics, start=1):

        content.extend(
            build_topic_section(
                department,
                topic,
                index
            )
        )

    content.extend([
        "",
        "Document Governance",
        "This handbook consolidates current business guidance.",
        "The applicable source policy takes precedence "
        "if conflicting information is identified.",
        f"Document owner: {config['owner']}.",
        "",
        "Synthetic document for educational use."
    ])

    return "\n".join(content)
