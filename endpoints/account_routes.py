from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from pwdlib import PasswordHash
import json
import os

router = APIRouter(prefix="/account", tags=["Accounts"])
USERS_FILE = "users.json"

# 1. Create the hasher once, reuse it everywhere
pwd = PasswordHash.recommended()

class AuthData(BaseModel):
    username: str
    password: str

def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r") as f:
        content = f.read()
    if not content:
        return {}
    return json.loads(content)

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=2)

@router.post("/register")
async def register(data: AuthData):
    users = load_users()

    if data.username in users:
        raise HTTPException(status_code=400, detail="Username already exists")

    hashed = pwd.hash(data.password)
    users[data.username] = {"password": hashed}
    save_users(users)

    return {"message": f"Account '{data.username}' created successfully"}

@router.post("/login")
async def login(data: AuthData):
    users = load_users()

    if data.username not in users:
        raise HTTPException(status_code=401, detail="Invalid username or password")

    stored_hash = users[data.username]["password"]

    if not pwd.verify(data.password, stored_hash):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    return {"message": f"Logged in as '{data.username}'"}