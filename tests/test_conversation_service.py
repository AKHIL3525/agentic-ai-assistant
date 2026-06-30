from services.conversation_service import (
    save_conversation,
    get_conversation_history
)

save_conversation(
    "session_001",
    "What warranty does AH-X18PEV have?",
    "10 years compressor warranty"
)

history = get_conversation_history(
    "session_001"
)

print(history)