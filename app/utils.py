# app/utils.py
import uuid

def generate_chat_id():
    return "chat_" + uuid.uuid4().hex[:8]

def generate_message_id():
    return "msg_" + uuid.uuid4().hex[:12]
