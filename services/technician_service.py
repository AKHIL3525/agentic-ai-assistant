from services.supabase_client import supabase
from rag.config import SUPABASE_TABLE_TECHNICIANS


def get_available_technicians(city: str):

    response = (
        supabase
        .table(SUPABASE_TABLE_TECHNICIANS)
        .select("*")
        .eq("city", city)
        .eq("available", True)
        .execute()
    )

    return response.data