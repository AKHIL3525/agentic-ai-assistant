from datetime import datetime

from services.ticket_service import (
    create_ticket
)
from rag.config import (
    ESCALATION_HIGH_PRIORITY_KEYWORDS,
    ESCALATION_DEFAULT_PRIORITY,
    TICKET_DEFAULT_STATUS
)


def _derive_priority(issue: str) -> str:
    issue_lower = issue.lower()
    if any(kw in issue_lower for kw in ESCALATION_HIGH_PRIORITY_KEYWORDS):
        return "High"
    return ESCALATION_DEFAULT_PRIORITY


def escalation_agent(
    customer_name,
    issue,
    priority: str = None
):

    resolved_priority = priority or _derive_priority(issue)

    ticket_number = (
        f"SHARP-"
        f"{datetime.now().year}-"
        f"{datetime.now().strftime('%H%M%S')}"
    )

    create_ticket(
        ticket_number,
        customer_name,
        issue,
        resolved_priority
    )

    return f"""
Issue Escalated Successfully

Ticket Number:
{ticket_number}

Customer:
{customer_name}

Priority:
{resolved_priority}

Status:
{TICKET_DEFAULT_STATUS}

Our support team will contact you shortly.
"""