import os

from dotenv import load_dotenv

load_dotenv()

AZURE_API_KEY = os.getenv(
    "AZURE_OPENAI_API_KEY"
)

AZURE_ENDPOINT = os.getenv(
    "AZURE_OPENAI_ENDPOINT"
)

AZURE_API_VERSION = os.getenv(
    "OPENAI_API_VERSION"
)

AZURE_EMBEDDING_DEPLOYMENT = os.getenv(
    "AZURE_EMBEDDING_DEPLOYMENT"
)

AZURE_CHAT_DEPLOYMENT = os.getenv(
    "AZURE_CHAT_DEPLOYMENT"
)

# ---------------------------------------------------------------------------
# Supabase table names — override via .env to support multi-tenant / staging
# ---------------------------------------------------------------------------

SUPABASE_TABLE_CONVERSATIONS = os.getenv(
    "SUPABASE_TABLE_CONVERSATIONS", "conversations"
)

SUPABASE_TABLE_CHAT_SESSIONS = os.getenv(
    "SUPABASE_TABLE_CHAT_SESSIONS", "chat_sessions"
)

SUPABASE_TABLE_TECHNICIANS = os.getenv(
    "SUPABASE_TABLE_TECHNICIANS", "technicians"
)

SUPABASE_TABLE_TICKETS = os.getenv(
    "SUPABASE_TABLE_TICKETS", "tickets"
)

SUPABASE_TABLE_INVENTORY = os.getenv(
    "SUPABASE_TABLE_INVENTORY", "inventory"
)

SUPABASE_TABLE_APPOINTMENTS = os.getenv(
    "SUPABASE_TABLE_APPOINTMENTS", "appointments"
)

# ---------------------------------------------------------------------------
# Application defaults
# ---------------------------------------------------------------------------

DEFAULT_CUSTOMER_NAME = os.getenv(
    "DEFAULT_CUSTOMER_NAME", "Valued Customer"
)

DEFAULT_APPOINTMENT_TIME = os.getenv(
    "DEFAULT_APPOINTMENT_TIME", "Next Available Slot"
)

TICKET_DEFAULT_STATUS = os.getenv(
    "TICKET_DEFAULT_STATUS", "Open"
)

ESCALATION_DEFAULT_PRIORITY = os.getenv(
    "ESCALATION_DEFAULT_PRIORITY", "Medium"
)

ESCALATION_HIGH_PRIORITY_KEYWORDS = [
    kw.strip()
    for kw in os.getenv(
        "ESCALATION_HIGH_PRIORITY_KEYWORDS",
        "urgent,immediately,asap,critical,broken,not working,emergency,damage,fire,flood"
    ).split(",")
]