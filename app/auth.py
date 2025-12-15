# app/auth.py
from fastapi import WebSocket, HTTPException
import jwt

SECRET = "LOCAL_SECRET_KEY"   # local development only


async def authenticate_websocket(websocket: WebSocket):
    token = websocket.query_params.get("token")

    if not token:
        await websocket.close(code=4001)
        raise HTTPException(status_code=400, detail="Token missing")

    try:
        payload = jwt.decode(token, SECRET, algorithms=["HS256"])
        return payload
    except Exception:
        await websocket.close(code=4002)
        raise HTTPException(status_code=403, detail="Invalid token")
