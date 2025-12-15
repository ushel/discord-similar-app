# app/websocket_manager.py
class WebSocketManager:
    def __init__(self):
        self.active = {}  # user_id → websocket

    async def connect(self, user_id, websocket):
        await websocket.accept()
        self.active[user_id] = websocket

    def disconnect(self, user_id):
        self.active.pop(user_id, None)

    async def send_to_user(self, user_id, data):
        ws = self.active.get(user_id)
        if ws:
            await ws.send_json(data)

    async def broadcast_to_users(self, user_ids, data):
        for uid in user_ids:
            ws = self.active.get(uid)
            if ws:
                await ws.send_json(data)


connection_manager = WebSocketManager()
