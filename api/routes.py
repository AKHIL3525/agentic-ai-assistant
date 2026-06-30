from uuid import uuid4

from fastapi import APIRouter, HTTPException

from api.schemas import (
    ChatRequest,
    ChatResponse,
    MessageItem,
    NewChatResponse,
    SessionItem,
    UpdateSessionTitleRequest,
)

from graph.workflow import graph

from services.conversation_service import (
    create_session,
    delete_session,
    get_all_sessions,
    get_conversation_history,
    get_session,
    update_session_title,
)

router = APIRouter()

@router.get("/health")
def health():

    return {
        "status": "ok"
    }


@router.post(
    "/new-chat",
    response_model=NewChatResponse
)
def new_chat():

    session_id = str(uuid4())
    create_session(
        session_id=session_id,
        title="New Chat"
    )

    return NewChatResponse(session_id=session_id)

@router.post(
    "/chat",
    response_model=ChatResponse
)
def chat(request: ChatRequest):

    if not get_session(request.session_id):
        raise HTTPException(
            status_code=404,
            detail="Session not found. Create a session via /new-chat first."
        )

    result = graph.invoke(
        {
            "query": request.message,
            "session_id": request.session_id
        }
    )

    return ChatResponse(
        session_id=request.session_id,
        response=result["final_response"]
    )

@router.get(
    "/history/{session_id}",
    response_model=list[MessageItem]
)
def history(session_id: str):

    if not get_session(session_id):
        raise HTTPException(
            status_code=404,
            detail="Session not found."
        )

    return get_conversation_history(
        session_id
    )

@router.get(
    "/sessions",
    response_model=list[SessionItem]
)
def sessions():

    return get_all_sessions()


@router.get(
    "/session/{session_id}",
    response_model=SessionItem
)
def session_detail(session_id: str):

    session = get_session(session_id)
    if not session:
        raise HTTPException(
            status_code=404,
            detail="Session not found."
        )

    return session


@router.patch(
    "/session/{session_id}/title",
    response_model=SessionItem
)
def patch_session_title(
    session_id: str,
    request: UpdateSessionTitleRequest
):

    updated = update_session_title(
        session_id=session_id,
        title=request.title
    )
    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Session not found."
        )

    return updated


@router.delete("/session/{session_id}")
def remove_session(session_id: str):

    deleted = delete_session(session_id)
    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Session not found."
        )

    return {
        "ok": True,
        "session_id": session_id
    }