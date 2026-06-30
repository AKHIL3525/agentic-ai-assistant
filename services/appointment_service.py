from services.supabase_client import supabase
from rag.config import SUPABASE_TABLE_APPOINTMENTS


def create_appointment(
    customer_name,
    technician_name,
    city,
    appointment_date,
    appointment_time
):

    response = (
        supabase
        .table(SUPABASE_TABLE_APPOINTMENTS)
        .insert(
            {
                "customer_name": customer_name,
                "technician_name": technician_name,
                "city": city,
                "appointment_date": appointment_date,
                "appointment_time": appointment_time,
                "status": "Scheduled"
            }
        )
        .execute()
    )

    return response.data