# app/chat_manager.py
class ChatManager:
    def __init__(self):
        # chat_id → set(user_ids)
        self.chats = {}

    def add_member(self, chat_id, user_id):
        self.chats.setdefault(chat_id, set()).add(user_id)

    def get_members(self, chat_id):
        return list(self.chats.get(chat_id, []))


chat_manager = ChatManager()
