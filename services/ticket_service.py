from services.supabase_client import supabase
from rag.config import SUPABASE_TABLE_TICKETS


def create_ticket(
    ticket_number,
    customer_name,
    issue,
    priority="Medium"
):

    response = (
        supabase
        .table(SUPABASE_TABLE_TICKETS)
        .insert(
            {
                "ticket_number":
                    ticket_number,

                "customer_name":
                    customer_name,

                "issue":
                    issue,

                "priority":
                    priority,

                "status":
                    "Open"
            }
        )
        .execute()
    )

    return response.data