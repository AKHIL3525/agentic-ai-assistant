from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from rag.config import (
    SUPABASE_TABLE_CHAT_SESSIONS,
    SUPABASE_TABLE_CONVERSATIONS,
)
from services.supabase_client import supabase

DEFAULT_CHAT_TITLE = "New Chat"


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _short_title_from_query(user_query: str, max_chars: int = 80) -> str:
    cleaned = " ".join(user_query.strip().split())
    if not cleaned:
        return DEFAULT_CHAT_TITLE
    return cleaned if len(cleaned) <= max_chars else f"{cleaned[: max_chars - 3]}..."


def create_session(session_id: str, title: str = DEFAULT_CHAT_TITLE, user_id: str | None = None) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "session_id": session_id,
        "title": title or DEFAULT_CHAT_TITLE,
    }
    if user_id is not None:
        payload["user_id"] = user_id

    response = (
        supabase
        .table(SUPABASE_TABLE_CHAT_SESSIONS)
        .insert(payload)
        .execute()
    )
    return response.data[0] if response.data else payload


def get_session(session_id: str) -> dict[str, Any] | None:
    response = (
        supabase
        .table(SUPABASE_TABLE_CHAT_SESSIONS)
        .select("*")
        .eq("session_id", session_id)
        .limit(1)
        .execute()
    )
    return response.data[0] if response.data else None


def _touch_session(session_id: str) -> dict[str, Any] | None:
    response = (
        supabase
        .table(SUPABASE_TABLE_CHAT_SESSIONS)
        .update({"updated_at": _utc_now_iso()})
        .eq("session_id", session_id)
        .execute()
    )
    return response.data[0] if response.data else None


def update_session_title(session_id: str, title: str) -> dict[str, Any] | None:
    safe_title = title.strip() or DEFAULT_CHAT_TITLE
    response = (
        supabase
        .table(SUPABASE_TABLE_CHAT_SESSIONS)
        .update(
            {
                "title": safe_title,
                "updated_at": _utc_now_iso(),
            }
        )
        .eq("session_id", session_id)
        .execute()
    )
    return response.data[0] if response.data else None


def save_conversation(session_id: str, user_query: str, ai_response: str) -> dict[str, Any]:
    existing_session = get_session(session_id)
    if not existing_session:
        raise ValueError(f"Session not found for session_id='{session_id}'")

    insert_response = (
        supabase
        .table(SUPABASE_TABLE_CONVERSATIONS)
        .insert(
            {
                "session_id": session_id,
                "user_query": user_query,
                "ai_response": ai_response,
            }
        )
        .execute()
    )

    _touch_session(session_id)

    current_title = (existing_session.get("title") or "").strip()
    if current_title in {"", DEFAULT_CHAT_TITLE}:
        update_session_title(session_id, _short_title_from_query(user_query))

    return insert_response.data[0] if insert_response.data else {
        "session_id": session_id,
        "user_query": user_query,
        "ai_response": ai_response,
    }


def get_conversation_history(session_id: str) -> list[dict[str, str]]:
    response = (
        supabase
        .table(SUPABASE_TABLE_CONVERSATIONS)
        .select("user_query, ai_response")
        .eq("session_id", session_id)
        .order("created_at")
        .execute()
    )

    rows = response.data or []
    history: list[dict[str, str]] = []

    for row in rows:
        user_query = row.get("user_query")
        ai_response = row.get("ai_response")

        if user_query:
            history.append({"role": "user", "content": str(user_query)})
        if ai_response:
            history.append({"role": "assistant", "content": str(ai_response)})

    return history


def get_all_sessions() -> list[dict[str, Any]]:
    response = (
        supabase
        .table(SUPABASE_TABLE_CHAT_SESSIONS)
        .select("session_id, title, user_id, created_at, updated_at")
        .order("updated_at", desc=True)
        .execute()
    )
    return response.data or []


def delete_session(session_id: str) -> bool:
    response = (
        supabase
        .table(SUPABASE_TABLE_CHAT_SESSIONS)
        .delete()
        .eq("session_id", session_id)
        .execute()
    )
    return bool(response.data)