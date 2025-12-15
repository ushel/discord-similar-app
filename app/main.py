# app/main.py
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

from app.auth import authenticate_websocket
from app.websocket_manager import connection_manager
from app.event_router import handle_ws_event


app = FastAPI()

# Allow local testing
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """
    One WebSocket per user.
    User authenticates using JWT sent as ?token=<jwt>
    """
    user = await authenticate_websocket(websocket)
    user_id = user["user_id"]

    # Register connection
    await connection_manager.connect(user_id, websocket)
    print(f"Connected: {user_id}")

    try:
        while True:
            event = await websocket.receive_json()
            await handle_ws_event(user_id, event)

    except WebSocketDisconnect:
        connection_manager.disconnect(user_id)
        print(f"Disconnected: {user_id}")
