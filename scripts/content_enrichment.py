# Synthetic NovaTech Solutions enrichment data (current policies only).
CONTENT_ENRICHMENT = {'hr': {'Employee Training': {'examples': ['An employee attending a course costing 600 USD will '
                                           'have 900 USD remaining from the 2026 annual training '
                                           'budget.',
                                           'An employee requesting an external certification must '
                                           'obtain HR approval before registration.'],
                              'exceptions': ['Mandatory compliance training is funded separately '
                                             'and does not reduce the individual training budget.',
                                             'Training expenses exceeding the annual budget '
                                             'require HR and Finance approval.'],
                              'workflow': ['Identify the required training course.',
                                           'Check the remaining annual training budget.',
                                           'Submit a training request through the HR portal.',
                                           'Obtain direct manager approval.',
                                           'Obtain HR approval for external certification exams.',
                                           'Complete the training and submit evidence of '
                                           'completion.'],
                              'related_documents': ['Employee Compensation',
                                                    'Promotion Guidelines',
                                                    'Expense Reimbursement',
                                                    'Regulatory Compliance']},
        'Employee Compensation': {'examples': ['A 10% bonus on a 24000 USD annual salary is 2400 '
                                               'USD.'],
                                  'exceptions': ['An off-cycle salary adjustment still requires HR '
                                                 'and Finance approval.'],
                                  'workflow': ['Collect salary review evidence',
                                               'Calculate proposed adjustment',
                                               'Obtain HR and Finance approval',
                                               'Record approved adjustment'],
                                  'related_documents': ['Financial Reporting',
                                                        'Promotion Guidelines']},
        'Flexible Working Hours': {'examples': ['An employee starting at 9 AM can meet core '
                                                'availability from 10 AM to 3 PM.'],
                                   'exceptions': ['A temporary schedule change still needs manager '
                                                  'approval.'],
                                   'workflow': ['Propose work schedule',
                                                'Check core availability',
                                                'Request manager approval',
                                                'Record approved hours'],
                                   'related_documents': ['Remote Work Policy',
                                                         'Employee Compensation']},
        'Parental Leave': {'examples': ['A planned leave starting July 1 should be requested by '
                                        'June 1.'],
                           'exceptions': ['Unexpected birth dates should be referred to HR for '
                                          'case-specific handling.'],
                           'workflow': ['Determine eligibility',
                                        'Collect supporting documents',
                                        'Submit HR portal request',
                                        'Confirm leave dates'],
                           'related_documents': ['Annual Leave Policy', 'Employee Benefits']},
        'Promotion Guidelines': {'examples': ['An employee with 14 months in a role can satisfy '
                                              'the tenure requirement.'],
                                 'exceptions': ['Meeting tenure alone does not guarantee '
                                                'promotion.'],
                                 'workflow': ['Check tenure',
                                              'Gather performance evaluations',
                                              'Submit nomination',
                                              'Obtain HR and management approval'],
                                 'related_documents': ['Performance Review',
                                                       'Employee Compensation']}},
 'it': {'Network Access': {'examples': ['A guest account issued at noon expires at noon the '
                                        'following day.'],
                           'exceptions': ['A lost MFA device must be referred to IT before '
                                          'restoring access.'],
                           'workflow': ['Verify identity',
                                        'Request network access',
                                        'Configure approved VPN and MFA',
                                        'Test connectivity'],
                           'related_documents': ['Password Reset Guide', 'Device Management']},
        'Cloud Infrastructure': {'examples': ['A 30-day month at 99.9% availability permits about '
                                              '43.2 minutes of downtime.'],
                                 'exceptions': ['Emergency infrastructure changes still require '
                                                'change management approval.'],
                                 'workflow': ['Select approved environment',
                                              'Apply resource tags',
                                              'Submit change request',
                                              'Validate service availability'],
                                 'related_documents': ['System Architecture',
                                                       'Release Management']},
        'Disaster Recovery': {'examples': ['A critical outage at 9 AM has a recovery target of 1 '
                                           'PM.'],
                              'exceptions': ['A missed recovery objective must be recorded and '
                                             'escalated to the incident manager.'],
                              'workflow': ['Declare recovery event',
                                           'Identify affected services',
                                           'Restore approved recovery point',
                                           'Verify service health'],
                              'related_documents': ['Data Backup', 'Business Continuity Plan']},
        'Data Backup': {'examples': ['A daily backup dated June 1 is subject to the 30-day '
                                     'retention rule.'],
                        'exceptions': ['A failed backup must be investigated rather than counted '
                                       'as successful.'],
                        'workflow': ['Check backup schedule',
                                     'Run backup job',
                                     'Verify completion',
                                     'Record restoration test results'],
                        'related_documents': ['Disaster Recovery', 'Cloud Infrastructure']},
        'Device Management': {'examples': ['A laptop issued in 2022 reaches its normal replacement '
                                           'year in 2026.'],
                              'exceptions': ['A damaged device can be referred to IT before the '
                                             'normal replacement date.'],
                              'workflow': ['Register device',
                                           'Apply security updates',
                                           'Review replacement eligibility',
                                           'Record device return'],
                              'related_documents': ['Network Access', 'Security Policy']}},
 'finance': {'Invoice Processing': {'examples': ['A repeated invoice with the same supplier and '
                                                 'invoice number requires duplicate screening.'],
                                    'exceptions': ['An invoice without a purchase order must be '
                                                   'held for resolution.'],
                                    'workflow': ['Verify purchase order',
                                                 'Check duplicate records',
                                                 'Resolve discrepancies',
                                                 'Schedule approved payment'],
                                    'related_documents': ['Vendor Payments', 'Payment Approval']},
             'Financial Reporting': {'examples': ['A quarterly report must be routed to the CFO '
                                                  'before release.'],
                                     'exceptions': ['A late report requires notification to the '
                                                    'Financial Controller, not omission of the '
                                                    'report.'],
                                     'workflow': ['Close reporting period',
                                                  'Reconcile accounts',
                                                  'Prepare USD report',
                                                  'Obtain applicable approval'],
                                     'related_documents': ['Annual Budget Planning',
                                                           'Invoice Processing']},
             'Payment Approval': {'examples': ['A payment of 12000 USD requires Finance Manager '
                                               'approval.'],
                                  'exceptions': ['Splitting a payment must not be used to bypass '
                                                 'approval thresholds.'],
                                  'workflow': ['Collect supporting documents',
                                               'Determine payment amount',
                                               'Route to appropriate approver',
                                               'Record decision'],
                                  'related_documents': ['Vendor Payments',
                                                        'Expense Reimbursement']},
             'Annual Budget Planning': {'examples': ['A 12% deviation from an approved budget '
                                                     'requires CFO approval.'],
                                        'exceptions': ['A proposed transfer from an unapproved '
                                                       'allocation must not proceed.'],
                                        'workflow': ['Collect department proposals',
                                                     'Review quarterly spending',
                                                     'Calculate deviations',
                                                     'Route exceptions to CFO'],
                                        'related_documents': ['Budget Controls',
                                                              'Financial Reporting']},
             'Vendor Payments': {'examples': ['A supplier requesting a new bank account must pass '
                                              'independent verification.'],
                                 'exceptions': ['Urgency does not remove the verification '
                                                'requirement.'],
                                 'workflow': ['Verify vendor',
                                              'Confirm bank details independently',
                                              'Obtain urgent approval when applicable',
                                              'Schedule payment batch'],
                                 'related_documents': ['Invoice Processing',
                                                       'Third-Party Risk Management']}},
 'operations': {'Quality Assurance': {'examples': ['Three defects in 100 units exceed the 2% '
                                                   'acceptable rate.'],
                                      'exceptions': ['Critical defects cannot be waived through '
                                                     'the routine monthly review.'],
                                      'workflow': ['Inspect deliverables',
                                                   'Calculate defect rate',
                                                   'Assign corrective actions',
                                                   'Record release decision'],
                                      'related_documents': ['Process Improvement',
                                                            'Code Review Standards']},
                'Inventory Management': {'examples': ['A warehouse with capacity for 1000 units '
                                                      'triggers replenishment at 200 units.'],
                                         'exceptions': ['Damaged stock must be recorded separately '
                                                        'from usable inventory.'],
                                         'workflow': ['Count inventory',
                                                      'Compare recorded stock',
                                                      'Investigate discrepancies',
                                                      'Submit replenishment request'],
                                         'related_documents': ['Supply Chain Management',
                                                               'Procurement Policy']},
                'Process Improvement': {'examples': ['A proposal to reduce processing time from 10 '
                                                     'to 8 minutes targets a 20% reduction.'],
                                        'exceptions': ['A pilot does not remove the requirement '
                                                       'for a documented impact assessment.'],
                                        'workflow': ['Submit proposal',
                                                     'Define measurable criteria',
                                                     'Assess impact',
                                                     'Review approved initiative'],
                                        'related_documents': ['Quality Assurance',
                                                              'Operational Risk']},
                'Supply Chain Management': {'examples': ['97 on-time deliveries out of 100 fall '
                                                         'below the 98% target.'],
                                            'exceptions': ['An alternative supplier still requires '
                                                           'procurement approval during a '
                                                           'shortage.'],
                                            'workflow': ['Measure supplier performance',
                                                         'Identify shortages',
                                                         'Escalate critical shortages',
                                                         'Request alternative supplier approval'],
                                            'related_documents': ['Inventory Management',
                                                                  'Vendor Payments']},
                'Operational Risk': {'examples': ['A critical incident detected at 10 AM must be '
                                                  'reported within one hour.'],
                                     'exceptions': ['Temporary mitigation does not replace the '
                                                    'required corrective action plan.'],
                                     'workflow': ['Identify risk',
                                                  'Classify severity',
                                                  'Notify responsible director',
                                                  'Submit corrective action plan'],
                                     'related_documents': ['Risk Assessment',
                                                           'Business Continuity Plan']}},
 'legal': {'Contract Management': {'examples': ['A contract expiring August 30 requires renewal '
                                                'review 60 days beforehand.'],
                                   'exceptions': ['An amendment cannot bypass approval because the '
                                                  'original contract was signed.'],
                                   'workflow': ['Register contract',
                                                'Obtain legal review',
                                                'Track renewal date',
                                                'Archive signed agreement'],
                                   'related_documents': ['Contract Termination',
                                                         'Non-Disclosure Agreements']},
           'Intellectual Property': {'examples': ['A team planning to embed third-party code must '
                                                  'verify its license first.'],
                                     'exceptions': ['Ownership disputes must be referred to '
                                                    'counsel rather than assumed to be resolved.'],
                                     'workflow': ['Identify intellectual property',
                                                  'Review applicable agreement',
                                                  'Check third-party licenses',
                                                  'Obtain written approval'],
                                     'related_documents': ['Code Review Standards',
                                                           'Contract Management']},
           'Non-Disclosure Agreements': {'examples': ['An agreement terminating in 2026 normally '
                                                      'retains confidentiality obligations for '
                                                      'three years.'],
                                         'exceptions': ['Any exception to the NDA process requires '
                                                        'Legal approval.'],
                                         'workflow': ['Identify confidential material',
                                                      'Prepare NDA',
                                                      'Obtain signatures',
                                                      'Record expiration obligations'],
                                         'related_documents': ['Data Protection Policy',
                                                               'Incident Reporting']},
           'Contract Termination': {'examples': ['A contract with its own notice clause must be '
                                                 'evaluated against that clause.'],
                                    'exceptions': ['Early termination requires legal review even '
                                                   'if both operational teams agree.'],
                                    'workflow': ['Review notice clause',
                                                 'Document outstanding obligations',
                                                 'Obtain legal review',
                                                 'Archive termination records'],
                                    'related_documents': ['Contract Management',
                                                          'Dispute Resolution']},
           'Dispute Resolution': {'examples': ['A dispute unresolved after 30 days must be '
                                               'escalated to the Legal Director.'],
                                  'exceptions': ['Negotiators cannot approve a settlement without '
                                                 'authorized executive approval.'],
                                  'workflow': ['Record dispute',
                                               'Notify Legal',
                                               'Attempt negotiation',
                                               'Escalate unresolved case'],
                                  'related_documents': ['Contract Management',
                                                        'Contract Termination']}},
 'administration': {'Facility Management': {'examples': ['A critical power fault requires '
                                                         'attention within two hours.'],
                                            'exceptions': ['A facility modification still requires '
                                                           'director approval when requested '
                                                           'during maintenance.'],
                                            'workflow': ['Log facility issue',
                                                         'Classify urgency',
                                                         'Assign maintenance team',
                                                         'Record completion'],
                                            'related_documents': ['Workplace Safety',
                                                                  'Office Equipment']},
                    'Visitor Registration': {'examples': ['A visitor arriving at 2 PM must return '
                                                          'or renew the badge before its 6 PM '
                                                          'expiry.'],
                                             'exceptions': ['An unregistered visitor should be '
                                                            'referred to office security rather '
                                                            'than admitted automatically.'],
                                             'workflow': ['Register visitor',
                                                          'Verify identification',
                                                          'Issue badge',
                                                          'Arrange employee escort'],
                                             'related_documents': ['Office Access Policy',
                                                                   'Workplace Safety']},
                    'Meeting Room Booking': {'examples': ['A standard booking from 9 AM to noon '
                                                          'meets the three-hour limit.'],
                                             'exceptions': ['Longer reservations should be '
                                                            'referred to Administration for '
                                                            'review.'],
                                             'workflow': ['Select room',
                                                          'Check availability',
                                                          'Submit booking',
                                                          'Release room after meeting'],
                                             'related_documents': ['Facility Management',
                                                                   'Office Equipment']},
                    'Office Equipment': {'examples': ['A 650 USD equipment request needs manager '
                                                      'approval.'],
                                         'exceptions': ['Damaged equipment reporting remains '
                                                        'necessary even if replacement is already '
                                                        'requested.'],
                                         'workflow': ['Submit equipment request',
                                                      'Check cost threshold',
                                                      'Obtain approval',
                                                      'Record delivery'],
                                         'related_documents': ['Procurement Policy',
                                                               'Facility Management']},
                    'Workplace Safety': {'examples': ['An accident occurring at 11 AM must be '
                                                      'reported within one hour.'],
                                         'exceptions': ['A blocked emergency exit requires '
                                                        'immediate attention rather than waiting '
                                                        'for a drill.'],
                                         'workflow': ['Report hazard',
                                                      'Notify safety manager',
                                                      'Document corrective action',
                                                      'Verify safe condition'],
                                         'related_documents': ['Facility Management',
                                                               'Incident Reporting']}},
 'customer_support': {'Customer Complaint Handling': {'examples': ['A complaint received at the '
                                                                   'start of business must be '
                                                                   'acknowledged within four '
                                                                   'business hours.'],
                                                      'exceptions': ['Unresolved complaints must '
                                                                     'be escalated instead of '
                                                                     'closed to meet a target.'],
                                                      'workflow': ['Register complaint in CRM',
                                                                   'Acknowledge customer',
                                                                   'Investigate issue',
                                                                   'Record resolution or escalate'],
                                                      'related_documents': ['Ticket Escalation',
                                                                            'Customer '
                                                                            'Satisfaction']},
                      'Refund Procedures': {'examples': ['A 120 USD eligible refund requires '
                                                         'supervisor approval.'],
                                            'exceptions': ['A request outside 30 days must be '
                                                           'reviewed for eligibility rather than '
                                                           'automatically approved.'],
                                            'workflow': ['Verify purchase date',
                                                         'Check refund eligibility',
                                                         'Route approval by amount',
                                                         'Record refund processing'],
                                            'related_documents': ['Customer Complaint Handling',
                                                                  'Payment Approval']},
                      'Service Level Agreements': {'examples': ['A Priority 1 ticket opened at 10 '
                                                                'AM requires an initial response '
                                                                'by 10:15 AM.'],
                                                   'exceptions': ['A response is not the same as '
                                                                  'resolution; both timestamps '
                                                                  'should be recorded.'],
                                                   'workflow': ['Classify ticket priority',
                                                                'Calculate response deadline',
                                                                'Respond to customer',
                                                                'Record SLA outcome'],
                                                   'related_documents': ['Ticket Escalation',
                                                                         'Customer Complaint '
                                                                         'Handling']},
                      'Ticket Escalation': {'examples': ['A Level 1 technical ticket unresolved '
                                                         'after two hours requires escalation.'],
                                            'exceptions': ['Critical production incidents bypass '
                                                           'the normal waiting period.'],
                                            'workflow': ['Record ticket ID',
                                                         'Perform initial troubleshooting',
                                                         'Attach history',
                                                         'Route to appropriate support level'],
                                            'related_documents': ['Service Level Agreements',
                                                                  'Incident Response Runbook']},
                      'Customer Satisfaction': {'examples': ['A rating of 2 out of 5 requires '
                                                             'follow-up within 48 hours.'],
                                                'exceptions': ['A low rating must not be removed '
                                                               'from monthly reporting.'],
                                                'workflow': ['Send survey after closure',
                                                             'Record rating',
                                                             'Arrange required follow-up',
                                                             'Review monthly report'],
                                                'related_documents': ['Customer Complaint Handling',
                                                                      'Service Level Agreements']}},
 'sales': {'Product Pricing': {'examples': ['Two Professional subscriptions cost 298 USD per month '
                                            'before discounts.'],
                               'exceptions': ['Enterprise pricing starts at 499 USD and is not a '
                                              'fixed final quotation.'],
                               'workflow': ['Identify subscription tier',
                                            'Check current price',
                                            'Prepare quotation',
                                            'Review pricing changes'],
                               'related_documents': ['Discount Approval', 'Customer Acquisition']},
           'Sales Commission': {'examples': ['Eligible revenue of 20000 USD yields a standard '
                                             'commission of 1000 USD.'],
                                'exceptions': ['Cancelled contracts must be excluded before '
                                               'commission calculation.'],
                                'workflow': ['Collect eligible revenue',
                                             'Remove cancelled contracts',
                                             'Calculate commission',
                                             'Record monthly calculation'],
                                'related_documents': ['Product Pricing', 'Financial Reporting']},
           'Lead Qualification': {'examples': ['A lead without a confirmed budget has an '
                                               'incomplete qualification assessment.'],
                                  'exceptions': ['An inactive lead must still be reviewed after 30 '
                                                 'days.'],
                                  'workflow': ['Review new lead',
                                               'Assess budget authority need and timeline',
                                               'Register qualified lead',
                                               'Schedule follow-up'],
                                  'related_documents': ['Customer Acquisition',
                                                        'Sales Commission']},
           'Customer Acquisition': {'examples': ['An enterprise customer receives a dedicated '
                                                 'account manager after acquisition.'],
                                    'exceptions': ['Onboarding cannot substitute for identity and '
                                                   'business verification.'],
                                    'workflow': ['Verify customer details',
                                                 'Record signed contract',
                                                 'Start onboarding',
                                                 'Assign account manager when applicable'],
                                    'related_documents': ['Lead Qualification',
                                                          'Contract Management']},
           'Discount Approval': {'examples': ['A 12% discount requires Sales Manager approval.'],
                                 'exceptions': ['A discount above 15% must be routed to the Sales '
                                                'Director.'],
                                 'workflow': ['Calculate requested discount',
                                              'Identify approver',
                                              'Obtain decision',
                                              'Record approved discount in CRM'],
                                 'related_documents': ['Product Pricing', 'Sales Commission']}},
 'engineering': {'System Architecture': {'examples': ['A new external API must communicate using '
                                                      'HTTPS.'],
                                         'exceptions': ['A proposed architecture deviation must be '
                                                        'documented and reviewed rather than '
                                                        'silently deployed.'],
                                         'workflow': ['Define service architecture',
                                                      'Check scaling requirements',
                                                      'Record architecture decision',
                                                      'Review approved standards'],
                                         'related_documents': ['API Documentation',
                                                               'Cloud Infrastructure']},
                 'Software Development Lifecycle': {'examples': ['A feature without acceptance '
                                                                 'criteria is not ready for normal '
                                                                 'implementation planning.'],
                                                    'exceptions': ['A critical defect blocks '
                                                                   'production deployment even '
                                                                   'when other tests pass.'],
                                                    'workflow': ['Document acceptance criteria',
                                                                 'Implement changes in Git',
                                                                 'Run automated tests',
                                                                 'Review release readiness'],
                                                    'related_documents': ['Code Review Standards',
                                                                          'Release Management']},
                 'Code Review Standards': {'examples': ['A pull request with one approval does not '
                                                        'satisfy the two-reviewer rule.'],
                                           'exceptions': ['Secrets discovered during review must '
                                                          'be removed and reported for '
                                                          'remediation.'],
                                           'workflow': ['Open pull request',
                                                        'Run unit tests',
                                                        'Check coverage and secrets',
                                                        'Obtain two approvals'],
                                           'related_documents': ['Software Development Lifecycle',
                                                                 'Security Policy']},
                 'API Documentation': {'examples': ['A breaking change to version 1 requires a new '
                                                    'major version.'],
                                       'exceptions': ['Deprecation does not remove the obligation '
                                                      'to provide at least 90 days notice.'],
                                       'workflow': ['Document endpoints',
                                                    'Include authentication and errors',
                                                    'Review compatibility',
                                                    'Publish version notice'],
                                       'related_documents': ['System Architecture',
                                                             'Release Management']},
                 'Release Management': {'examples': ['A deployment at 4 PM requires monitoring '
                                                     'until at least 4 PM the next day.'],
                                        'exceptions': ['An emergency release still requires '
                                                       'director approval and a rollback plan.'],
                                        'workflow': ['Prepare release candidate',
                                                     'Approve rollback plan',
                                                     'Deploy approved release',
                                                     'Monitor for 24 hours'],
                                        'related_documents': ['Software Development Lifecycle',
                                                              'Disaster Recovery']}},
 'compliance': {'Internal Audit': {'examples': ['A critical finding logged on June 1 requires '
                                                'corrective action within 15 days.'],
                                   'exceptions': ['A finding cannot be marked closed without '
                                                  'evidence of correction.'],
                                   'workflow': ['Plan audit',
                                                'Classify findings',
                                                'Assign corrective actions',
                                                'Archive evidence'],
                                   'related_documents': ['Regulatory Compliance',
                                                         'Risk Assessment']},
                'Risk Assessment': {'examples': ['A risk scored 22 requires executive review.'],
                                    'exceptions': ['A risk below the escalation threshold still '
                                                   'requires an assigned owner.'],
                                    'workflow': ['Identify risk',
                                                 'Evaluate likelihood and impact',
                                                 'Assign owner',
                                                 'Escalate qualifying score'],
                                    'related_documents': ['Operational Risk',
                                                          'Third-Party Risk Management']},
                'Regulatory Compliance': {'examples': ['A quarterly review should record the '
                                                       'requirements assessed and supporting '
                                                       'evidence.'],
                                          'exceptions': ['An exception requires written '
                                                         'authorization rather than informal '
                                                         'consent.'],
                                          'workflow': ['Identify applicable requirements',
                                                       'Collect compliance evidence',
                                                       'Review training completion',
                                                       'Document exceptions'],
                                          'related_documents': ['Internal Audit',
                                                                'Employee Training']},
                'Incident Reporting': {'examples': ['A suspected violation identified at noon must '
                                                    'be reported within 24 hours.'],
                                       'exceptions': ['Critical incidents must be escalated '
                                                      'immediately rather than waiting for the '
                                                      'standard deadline.'],
                                       'workflow': ['Record suspected violation',
                                                    'Submit confidential report',
                                                    'Classify severity',
                                                    'Escalate and protect records'],
                                       'related_documents': ['Data Protection Policy',
                                                             'Internal Audit']},
                'Third-Party Risk Management': {'examples': ['A high-risk vendor assessed in '
                                                             'January is due for reassessment six '
                                                             'months later.'],
                                                'exceptions': ['Urgent procurement does not remove '
                                                               'the requirement for vendor risk '
                                                               'assessment before approval.'],
                                                'workflow': ['Collect vendor information',
                                                             'Assess risk',
                                                             'Document compliance verification',
                                                             'Schedule reassessment'],
                                                'related_documents': ['Vendor Payments',
                                                                      'Supply Chain Management']}}}
