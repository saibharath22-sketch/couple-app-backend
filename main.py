from fastapi import FastAPI
from pydantic import BaseModel
import uuid

app = FastAPI()

# Temporary in-memory storage (we'll replace later)
USERS = {}
COUPLES = {}

class SignupRequest(BaseModel):
    email: str
    password: str

class LoginRequest(BaseModel):
    email: str
    password: str

@app.post("/signup")
def signup(data: SignupRequest):
    user_id = data.email.replace("@", "_").replace(".", "_")
    if user_id in USERS:
        return {"error": "User already exists"}

    USERS[user_id] = {
        "email": data.email,
        "password": data.password,
        "coupleId": ""
    }
    return {"status": "ok", "userId": user_id}

@app.post("/login")
def login(data: LoginRequest):
    user_id = data.email.replace("@", "_").replace(".", "_")
    user = USERS.get(user_id)

    if not user or user["password"] != data.password:
        return {"error": "Invalid credentials"}

    return {
        "status": "ok",
        "userId": user_id,
        "coupleId": user["coupleId"]
    }

@app.post("/create-couple")
def create_couple(userId: str):
    couple_id = "CPL-" + uuid.uuid4().hex[:6]
    COUPLES[couple_id] = {
        "partner1": userId,
        "partner2": ""
    }
    USERS[userId]["coupleId"] = couple_id
    return {"coupleId": couple_id}

@app.post("/join-couple")
def join_couple(userId: str, coupleId: str):
    if coupleId not in COUPLES:
        return {"error": "Invalid couple code"}

    COUPLES[coupleId]["partner2"] = userId
    USERS[userId]["coupleId"] = coupleId
    return {"status": "paired"}
