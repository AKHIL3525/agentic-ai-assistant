from services.conversation_service import (
    get_conversation_history
)

history = get_conversation_history(
    "demo_user"
)

for message in history:

    print(message)