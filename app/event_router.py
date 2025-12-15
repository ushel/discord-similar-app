# { "type": "message", "chat_id": "chat_1001", "text": "hello!" }
# { "type": "typing", "chat_id": "chat_1001" }
# { "type": "history", "chat_id": "chat_1001" }

# app/event_router.py
from app.chat_manager import chat_manager
from app.websocket_manager import connection_manager
from app.storage_manager import append_message, load_history


async def handle_ws_event(sender_id, event):
    etype = event.get("type")
    chat_id = event.get("chat_id")

    # -----------------------------
    # 1. USER SENDS MESSAGE
    # -----------------------------
    if etype == "message":
        text = event["text"]

        # Save message in text file
        append_message(chat_id, sender_id, text)

        # Delivery receipt back to sender
        await connection_manager.send_to_user(sender_id, {
            "type": "delivered",
            "chat_id": chat_id
        })

        # Broadcast to all users in the chat
        outgoing = {
            "type": "message",
            "chat_id": chat_id,
            "sender": sender_id,
            "text": text
        }
        members = chat_manager.get_members(chat_id)
        await connection_manager.broadcast_to_users(members, outgoing)

    # -----------------------------
    # 2. TYPING INDICATOR
    # -----------------------------
    elif etype == "typing":
        members = chat_manager.get_members(chat_id)
        notify = {
            "type": "typing",
            "chat_id": chat_id,
            "sender": sender_id
        }
        await connection_manager.broadcast_to_users(members, notify)

    # -----------------------------
    # 3. LOAD TODAY'S CHAT HISTORY
    # -----------------------------
    elif etype == "history":
        history = load_history(chat_id)
        await connection_manager.send_to_user(sender_id, {
            "type": "history",
            "chat_id": chat_id,
            "messages": history
        })
