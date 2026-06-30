from services.supabase_client import supabase

response = (
    supabase
    .table("inventory")
    .select("*")
    .execute()
)

print(response.data)