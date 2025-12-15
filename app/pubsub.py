# app/storage_manager.py
import os
from datetime import datetime

BASE_DIR = "storage/chats"
os.makedirs(BASE_DIR, exist_ok=True)


def append_message(chat_id, sender_id, text):
    today = datetime.now().strftime("%Y-%m-%d")
    file_path = f"{BASE_DIR}/{chat_id}_{today}.txt"

    line = f"{datetime.now()} | {sender_id} | {text}\n"

    with open(file_path, "a", encoding="utf-8") as f:
        f.write(line)


def load_history(chat_id):
    today = datetime.now().strftime("%Y-%m-%d")
    file_path = f"{BASE_DIR}/{chat_id}_{today}.txt"

    if not os.path.exists(file_path):
        return []

    with open(file_path, "r", encoding="utf-8") as f:
        return f.readlines()
