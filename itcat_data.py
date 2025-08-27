#itcat_data.py

# This dictionary stores compliance-related data.
# Each entry is a dictionary representing a compliance task or activity.

COMPLIANCE_ACTIVITIES = {
    "user_access_review": {
        "name": "User Access Review",
        "description": "Quarterly review of user access rights to ensure the principle of least privilege.",
        "documents_required": ["User Access Report", "Manager Approval Form"],
        "task_frequency": "Quarterly",
        "email_template": "Hello, it's time for the quarterly user access review. Please find the report attached and complete the review by [Due Date]."
    },
    "change_management_reconciliation": {
        "name": "Change Management Reconciliation",
        "description": "Monthly reconciliation of change requests to verify that all changes are authorized and properly documented.",
        "documents_required": ["Change Request Log", "Approval Records"],
        "task_frequency": "Monthly",
        "email_template": "Hi, please provide documentation for the latest change management reconciliation. Due by [Due Date]."
    },
    "major_incident_reconciliation": {
        "name": "Major Incident Reconciliation",
        "description": "Review and documentation of all major security incidents to ensure they were handled according to protocol.",
        "documents_required": ["Incident Report", "Forensic Analysis Log", "Lessons Learned Report"],
        "task_frequency": "Ad-hoc",
        "email_template": "A new major incident has been logged. Please submit the required documentation by [Due Date]."
    }
}
