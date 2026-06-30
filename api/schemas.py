from pydantic import BaseModel


class ChatRequest(BaseModel):

    session_id: str

    message: str


class ChatResponse(BaseModel):

    session_id: str

    response: str


class NewChatResponse(BaseModel):

    session_id: str


class MessageItem(BaseModel):

    role: str

    content: str


class SessionItem(BaseModel):

    session_id: str

    title: str

    user_id: str | None = None

    created_at: str | None = None

    updated_at: str | None = None


class UpdateSessionTitleRequest(BaseModel):

    title: str