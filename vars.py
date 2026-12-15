import os
from os import environ

def required(name):
    value = environ.get(name, "").strip()
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value

def user_ids(name, default=""):
    result = []
    for part in environ.get(name, default).split(","):
        if part.strip():
            result.append(int(part.strip()))
    return result

API_ID = int(required("API_ID"))
API_HASH = required("API_HASH")
BOT_TOKEN = required("BOT_TOKEN")
OWNER = int(required("OWNER"))
CREDIT = environ.get("CREDIT", "Uploader Bot")
TOTAL_USERS = user_ids("TOTAL_USERS")
AUTH_USERS = user_ids("AUTH_USERS")
if OWNER not in AUTH_USERS:
    AUTH_USERS.append(OWNER)
