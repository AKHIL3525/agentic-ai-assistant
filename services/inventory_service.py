from services.supabase_client import supabase
from rag.config import SUPABASE_TABLE_INVENTORY


def find_part(part_name: str):

    response = (
        supabase
        .table(SUPABASE_TABLE_INVENTORY)
        .select("*")
        .ilike(
            "part_name",
            f"%{part_name}%"
        )
        .execute()
    )

    return response.data