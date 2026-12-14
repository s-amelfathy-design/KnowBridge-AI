
BUSINESS_KNOWLEDGE = {
    "hr": {
        "Employee Compensation": {
            "owner": "HR Compensation Manager",
            "access_level": "HR Only",
            "rules": [
                "Salary reviews are conducted annually in April.",
                "Performance bonuses range from 5% to 15% of annual base salary.",
                "Overtime requires prior manager approval.",
                "Salary adjustments require HR and Finance approval."
            ]
        },
        "Flexible Working Hours": {
            "owner": "HR Operations Manager",
            "access_level": "All Employees",
            "rules": [
                "Employees must work 8 hours per working day.",
                "Flexible starting hours are between 8 AM and 10 AM.",
                "Core availability is from 10 AM to 3 PM.",
                "Flexible schedules require direct manager approval."
            ]
        },
        "Parental Leave": {
            "owner": "HR Benefits Manager",
            "access_level": "All Employees",
            "rules": [
                "Eligible employees receive 16 weeks of paid maternity leave.",
                "Eligible employees receive 15 working days of paid paternity leave.",
                "Planned parental leave requires 30 days advance notice.",
                "Supporting documentation must be submitted through the HR portal."
            ]
        },
        "Employee Training": {
            "owner": "Learning and Development Manager",
            "access_level": "All Employees",
            "rules": [
                "Each employee receives an annual training budget of 1500 USD.",
                "Training expenses require manager approval.",
                "Mandatory compliance training must be completed annually.",
                "External certification exams require HR approval."
            ]
        },
        "Promotion Guidelines": {
            "owner": "HR Talent Manager",
            "access_level": "All Employees",
            "rules": [
                "Employees must complete at least 12 months in their current role.",
                "Promotion reviews are conducted in June and December.",
                "Candidates must have satisfactory performance evaluations.",
                "Final promotion approval requires HR and department management."
            ]
        }
    }
}


BUSINESS_KNOWLEDGE.update({
    "it": {
        "Network Access": {
            "owner": "Network Security Manager",
            "access_level": "All Employees",
            "rules": [
                "Remote network access requires an approved VPN.",
                "Multi-factor authentication is mandatory.",
                "Inactive VPN sessions expire after 30 minutes.",
                "Guest network access expires after 24 hours."
            ]
        },
        "Cloud Infrastructure": {
            "owner": "Cloud Infrastructure Manager",
            "access_level": "IT Only",
            "rules": [
                "Production workloads must use approved cloud environments.",
                "Production infrastructure requires 99.9% availability.",
                "Cloud resources must include department and project tags.",
                "Infrastructure changes require change management approval."
            ]
        },
        "Disaster Recovery": {
            "owner": "IT Continuity Manager",
            "access_level": "IT Only",
            "rules": [
                "Critical systems have a recovery time objective of 4 hours.",
                "The recovery point objective is 1 hour.",
                "Disaster recovery exercises occur every 6 months.",
                "Recovery activities require incident manager approval."
            ]
        },
        "Data Backup": {
            "owner": "Database Administrator",
            "access_level": "IT Only",
            "rules": [
                "Incremental backups are performed every 24 hours.",
                "Full backups are performed every Sunday.",
                "Daily backups are retained for 30 days.",
                "Backup restoration tests occur every quarter."
            ]
        },
        "Device Management": {
            "owner": "IT Asset Manager",
            "access_level": "All Employees",
            "rules": [
                "Company laptops are replaced every 4 years.",
                "Security updates must be installed within 7 days.",
                "Lost devices must be reported within 1 hour.",
                "Personal devices require IT approval before accessing company resources."
            ]
        }
    },
    "finance": {
        "Invoice Processing": {
            "owner": "Accounts Payable Manager",
            "access_level": "Finance Only",
            "rules": [
                "Invoices must include a valid purchase order number.",
                "Standard payment terms are 30 calendar days.",
                "Invoice discrepancies must be resolved within 5 working days.",
                "Duplicate invoices must be rejected."
            ]
        },
        "Financial Reporting": {
            "owner": "Financial Controller",
            "access_level": "Finance Only",
            "rules": [
                "Monthly financial reports are due by the fifth working day.",
                "Quarterly reports require CFO approval.",
                "Financial records must be retained for 7 years.",
                "All financial reports must use USD as the reporting currency."
            ]
        },
        "Payment Approval": {
            "owner": "Treasury Manager",
            "access_level": "Finance Only",
            "rules": [
                "Payments below 5000 USD require department manager approval.",
                "Payments from 5000 to 25000 USD require Finance Manager approval.",
                "Payments above 25000 USD require CFO approval.",
                "Payment requests must include supporting documentation."
            ]
        },
        "Annual Budget Planning": {
            "owner": "Budget Planning Manager",
            "access_level": "Finance Only",
            "rules": [
                "Annual budget proposals must be submitted by October 31.",
                "Department budgets are reviewed quarterly.",
                "Budget deviations above 10% require CFO approval.",
                "Unapproved budget allocations cannot be transferred."
            ]
        },
        "Vendor Payments": {
            "owner": "Vendor Finance Manager",
            "access_level": "Finance Only",
            "rules": [
                "Vendors must complete financial verification before payment.",
                "Bank account changes require independent verification.",
                "Vendor payment batches are processed every Thursday.",
                "Urgent payments require Finance Manager approval."
            ]
        }
    }
})


BUSINESS_KNOWLEDGE.update({
    "operations": {
        "Quality Assurance": {
            "owner": "Quality Assurance Manager",
            "access_level": "Operations Only",
            "rules": [
                "All deliverables must pass quality checks before release.",
                "The maximum acceptable defect rate is 2%.",
                "Critical defects must be resolved within 24 hours.",
                "Quality performance reports are reviewed monthly."
            ]
        },
        "Inventory Management": {
            "owner": "Inventory Manager",
            "access_level": "Operations Only",
            "rules": [
                "Physical inventory counts are conducted monthly.",
                "Inventory discrepancies above 3% require investigation.",
                "Stock replenishment is triggered at 20% of maximum capacity.",
                "Damaged inventory must be reported within 48 hours."
            ]
        },
        "Process Improvement": {
            "owner": "Continuous Improvement Manager",
            "access_level": "All Employees",
            "rules": [
                "Employees may submit improvement proposals through the operations portal.",
                "Improvement proposals must include measurable success criteria.",
                "Approved initiatives are reviewed every 30 days.",
                "Process changes require documented impact assessments."
            ]
        },
        "Supply Chain Management": {
            "owner": "Supply Chain Manager",
            "access_level": "Operations Only",
            "rules": [
                "Suppliers must complete an annual performance assessment.",
                "The target on-time delivery rate is 98%.",
                "Critical supply shortages must be escalated within 2 hours.",
                "Alternative suppliers require procurement approval."
            ]
        },
        "Operational Risk": {
            "owner": "Operational Risk Manager",
            "access_level": "Operations Only",
            "rules": [
                "Operational risk assessments are conducted quarterly.",
                "High-risk activities require department director approval.",
                "Critical operational incidents must be reported within 1 hour.",
                "Corrective action plans must be submitted within 5 working days."
            ]
        }
    },
    "legal": {
        "Contract Management": {
            "owner": "Legal Contracts Manager",
            "access_level": "Legal Only",
            "rules": [
                "All external contracts require legal review before signature.",
                "Contract renewal reviews begin 60 days before expiration.",
                "Signed contracts must be retained for 7 years after expiration.",
                "Contract amendments require approval from all relevant parties."
            ]
        },
        "Intellectual Property": {
            "owner": "Intellectual Property Counsel",
            "access_level": "All Employees",
            "rules": [
                "Intellectual property created within assigned employment duties belongs to NovaTech Solutions, subject to applicable agreements and law.",
                "External use of company intellectual property requires written approval.",
                "Potential patentable inventions must be reported within 30 days.",
                "Third-party intellectual property requires appropriate licensing."
            ]
        },
        "Non-Disclosure Agreements": {
            "owner": "Legal Counsel",
            "access_level": "All Employees",
            "rules": [
                "External parties must sign an NDA before receiving confidential information.",
                "Standard confidentiality obligations remain effective for 3 years after agreement termination.",
                "NDA exceptions require Legal Department approval.",
                "Suspected confidentiality breaches must be reported within 24 hours."
            ]
        },
        "Contract Termination": {
            "owner": "Legal Affairs Manager",
            "access_level": "Legal Only",
            "rules": [
                "Standard contract termination requires 30 days written notice unless the contract specifies otherwise.",
                "Early termination requires legal review.",
                "Outstanding contractual obligations must be documented.",
                "Termination records must be retained for 7 years."
            ]
        },
        "Dispute Resolution": {
            "owner": "Legal Dispute Manager",
            "access_level": "Legal Only",
            "rules": [
                "Contractual disputes must be reported to Legal within 5 working days.",
                "Internal negotiation is the preferred initial resolution method.",
                "Unresolved disputes are escalated to the Legal Director after 30 days.",
                "Settlement agreements require authorized executive approval."
            ]
        }
    }
})


BUSINESS_KNOWLEDGE.update({
    "administration": {
        "Facility Management": {
            "owner": "Facilities Manager",
            "access_level": "Administration Only",
            "rules": [
                "Preventive facility maintenance is conducted monthly.",
                "Critical facility issues must be addressed within 2 hours.",
                "Routine maintenance requests must be completed within 3 working days.",
                "Facility modifications require Administration Director approval."
            ]
        },
        "Visitor Registration": {
            "owner": "Office Security Manager",
            "access_level": "All Employees",
            "rules": [
                "Visitors must be registered at least 24 hours before arrival.",
                "All visitors must present valid identification.",
                "Visitor access badges expire at 6 PM on the day of issuance.",
                "Visitors must be accompanied by an authorized employee."
            ]
        },
        "Meeting Room Booking": {
            "owner": "Office Administration Manager",
            "access_level": "All Employees",
            "rules": [
                "Meeting rooms must be reserved through the office booking system.",
                "Employees may book meeting rooms up to 30 days in advance.",
                "Standard meeting room reservations are limited to 3 hours.",
                "Reservations are automatically released after 15 minutes of inactivity."
            ]
        },
        "Office Equipment": {
            "owner": "Office Equipment Coordinator",
            "access_level": "All Employees",
            "rules": [
                "Office equipment requests must be submitted through the administration portal.",
                "Equipment requests exceeding 500 USD require manager approval.",
                "Standard equipment requests are fulfilled within 5 working days.",
                "Damaged equipment must be reported within 24 hours."
            ]
        },
        "Workplace Safety": {
            "owner": "Health and Safety Manager",
            "access_level": "All Employees",
            "rules": [
                "Emergency evacuation drills are conducted every 6 months.",
                "Workplace accidents must be reported within 1 hour.",
                "Employees must complete annual workplace safety training.",
                "Emergency exits must remain unobstructed at all times."
            ]
        }
    },
    "customer_support": {
        "Customer Complaint Handling": {
            "owner": "Customer Experience Manager",
            "access_level": "Customer Support Only",
            "rules": [
                "Customer complaints must be acknowledged within 4 business hours.",
                "Standard complaints must be resolved within 3 working days.",
                "Unresolved complaints must be escalated to a support supervisor.",
                "All complaint resolutions must be recorded in the CRM system."
            ]
        },
        "Refund Procedures": {
            "owner": "Customer Support Operations Manager",
            "access_level": "Customer Support Only",
            "rules": [
                "Eligible refund requests must be submitted within 30 calendar days of purchase.",
                "Refunds up to 100 USD may be approved by support agents.",
                "Refunds above 100 USD require supervisor approval.",
                "Approved refunds are processed within 7 working days."
            ]
        },
        "Service Level Agreements": {
            "owner": "Service Delivery Manager",
            "access_level": "All Employees",
            "rules": [
                "Priority 1 tickets require an initial response within 15 minutes.",
                "Priority 2 tickets require an initial response within 1 hour.",
                "Priority 3 tickets require an initial response within 4 business hours.",
                "Monthly SLA compliance must remain above 95%."
            ]
        },
        "Ticket Escalation": {
            "owner": "Technical Support Manager",
            "access_level": "Customer Support Only",
            "rules": [
                "Level 1 support handles standard customer inquiries.",
                "Unresolved Level 1 technical tickets are escalated after 2 hours.",
                "Critical production incidents must be escalated immediately to Level 3 support.",
                "Every escalation must include the ticket ID and troubleshooting history."
            ]
        },
        "Customer Satisfaction": {
            "owner": "Customer Quality Manager",
            "access_level": "Customer Support Only",
            "rules": [
                "Customer satisfaction surveys are sent after ticket closure.",
                "The target customer satisfaction score is 90% or higher.",
                "Customers providing ratings below 3 out of 5 must receive follow-up within 48 hours.",
                "Customer satisfaction reports are reviewed monthly."
            ]
        }
    }
})


BUSINESS_KNOWLEDGE.update({
    "sales": {
        "Product Pricing": {
            "owner": "Product Pricing Manager",
            "access_level": "Sales Only",
            "rules": [
                "The Basic subscription costs 49 USD per month.",
                "The Professional subscription costs 149 USD per month.",
                "The Enterprise subscription starts at 499 USD per month.",
                "Product pricing is reviewed quarterly."
            ]
        },
        "Sales Commission": {
            "owner": "Sales Compensation Manager",
            "access_level": "Sales Only",
            "rules": [
                "Standard sales commission is 5% of eligible revenue.",
                "Sales representatives exceeding their targets by 20% receive an additional 2% commission.",
                "Commissions are calculated monthly.",
                "Cancelled contracts are excluded from commission calculations."
            ]
        },
        "Lead Qualification": {
            "owner": "Sales Development Manager",
            "access_level": "Sales Only",
            "rules": [
                "New leads must be reviewed within 24 hours.",
                "Lead qualification requires budget, authority, need, and timeline assessment.",
                "Qualified leads must be registered in the CRM system.",
                "Inactive leads are reviewed after 30 days."
            ]
        },
        "Customer Acquisition": {
            "owner": "Business Development Manager",
            "access_level": "Sales Only",
            "rules": [
                "New customer accounts require identity and business verification.",
                "Customer onboarding must begin within 5 working days of contract signature.",
                "Enterprise customers receive a dedicated account manager.",
                "Customer acquisition performance is reviewed monthly."
            ]
        },
        "Discount Approval": {
            "owner": "Sales Director",
            "access_level": "Sales Only",
            "rules": [
                "Sales representatives may approve discounts up to 5%.",
                "Discounts above 5% and up to 15% require Sales Manager approval.",
                "Discounts above 15% require Sales Director approval.",
                "All approved discounts must be documented in the CRM."
            ]
        }
    },
    "engineering": {
        "System Architecture": {
            "owner": "Principal Software Architect",
            "access_level": "Engineering Only",
            "rules": [
                "Production services must use approved architectural standards.",
                "External API communication must use HTTPS.",
                "Critical services must support horizontal scaling.",
                "Architecture decisions must be recorded in Architecture Decision Records."
            ]
        },
        "Software Development Lifecycle": {
            "owner": "Software Engineering Manager",
            "access_level": "Engineering Only",
            "rules": [
                "All source code must be maintained in approved Git repositories.",
                "New features require documented acceptance criteria.",
                "Production releases require successful automated testing.",
                "Critical defects must be resolved before production deployment."
            ]
        },
        "Code Review Standards": {
            "owner": "Engineering Quality Lead",
            "access_level": "Engineering Only",
            "rules": [
                "Every pull request requires at least two reviewer approvals.",
                "New business logic must include unit tests.",
                "The minimum unit test coverage target is 80%.",
                "Sensitive credentials must never be committed to source control."
            ]
        },
        "API Documentation": {
            "owner": "API Platform Manager",
            "access_level": "Engineering Only",
            "rules": [
                "REST APIs must include OpenAPI documentation.",
                "Breaking API changes require a new major version.",
                "Deprecated API versions require at least 90 days notice.",
                "API documentation must include authentication and error response examples."
            ]
        },
        "Release Management": {
            "owner": "Release Engineering Manager",
            "access_level": "Engineering Only",
            "rules": [
                "Standard production releases occur every two weeks.",
                "Production deployments require an approved rollback plan.",
                "Emergency releases require Engineering Director approval.",
                "Post-deployment monitoring must continue for at least 24 hours."
            ]
        }
    },
    "compliance": {
        "Internal Audit": {
            "owner": "Internal Audit Manager",
            "access_level": "Compliance Only",
            "rules": [
                "Internal audits are conducted twice per year.",
                "Audit findings must be classified by severity.",
                "Critical audit findings require corrective action within 15 days.",
                "Audit records must be retained for 7 years."
            ]
        },
        "Risk Assessment": {
            "owner": "Enterprise Risk Manager",
            "access_level": "Compliance Only",
            "rules": [
                "Enterprise risk assessments are conducted quarterly.",
                "Risks are evaluated using likelihood and impact scores.",
                "Risks scoring 20 or above require executive review.",
                "Every identified risk must have an assigned owner."
            ]
        },
        "Regulatory Compliance": {
            "owner": "Compliance Director",
            "access_level": "Compliance Only",
            "rules": [
                "Applicable regulatory requirements must be reviewed quarterly.",
                "Employees must complete annual compliance training.",
                "Compliance exceptions require written authorization.",
                "Evidence of regulatory compliance must be documented."
            ]
        },
        "Incident Reporting": {
            "owner": "Compliance Incident Manager",
            "access_level": "All Employees",
            "rules": [
                "Suspected compliance violations must be reported within 24 hours.",
                "Employees may submit confidential incident reports.",
                "Critical compliance incidents require immediate escalation.",
                "Incident investigations must maintain confidentiality."
            ]
        },
        "Third-Party Risk Management": {
            "owner": "Third-Party Risk Manager",
            "access_level": "Compliance Only",
            "rules": [
                "Third-party vendors require risk assessment before approval.",
                "High-risk vendors are reassessed every 6 months.",
                "Standard-risk vendors are reassessed annually.",
                "Vendor approval requires documented compliance verification."
            ]
        }
    }
})


HISTORICAL_POLICIES = {
    "hr": {
        "Employee Training": {
            "version": "1.0",
            "effective_date": "January 1, 2025",
            "expiry_date": "December 31, 2025",
            "status": "Archived",
            "rules": [
                "Each employee receives an annual training budget of 1000 USD.",
                "Training expenses require manager approval.",
                "Mandatory compliance training must be completed annually.",
                "External certification exams require HR approval."
            ]
        },
        "Flexible Working Hours": {
            "version": "1.0",
            "effective_date": "January 1, 2025",
            "expiry_date": "December 31, 2025",
            "status": "Archived",
            "rules": [
                "Employees must work 8 hours per working day.",
                "Flexible starting hours are between 8 AM and 9 AM.",
                "Core availability is from 10 AM to 4 PM.",
                "Flexible schedules require direct manager approval."
            ]
        }
    },
    "it": {
        "Data Backup": {
            "version": "1.0",
            "effective_date": "January 1, 2025",
            "expiry_date": "December 31, 2025",
            "status": "Archived",
            "rules": [
                "Incremental backups are performed every 48 hours.",
                "Full backups are performed every Sunday.",
                "Daily backups are retained for 15 days.",
                "Backup restoration tests occur every 6 months."
            ]
        }
    }
}
