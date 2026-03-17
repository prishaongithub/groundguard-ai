from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import hashlib

from app.database import supabase
from app.models.api_key import generate_api_key

router = APIRouter()


# -------------------------
# Request Models
# -------------------------

class SignupRequest(BaseModel):
    email: str
    password: str


class LoginRequest(BaseModel):
    email: str
    password: str


class ApiKeyRequest(BaseModel):
    email: str


# -------------------------
# Signup
# -------------------------

@router.post("/signup")
def signup(request: SignupRequest):

    password_hash = hashlib.sha256(request.password.encode()).hexdigest()

    supabase.table("users").insert({
        "email": request.email,
        "password_hash": password_hash
    }).execute()

    return {"message": "User created"}


# -------------------------
# Login
# -------------------------

@router.post("/login")
def login(request: LoginRequest):

    user = supabase.table("users").select("*").eq("email", request.email).execute()

    if not user.data:
        raise HTTPException(status_code=404, detail="User not found")

    user_data = user.data[0]

    password_hash = hashlib.sha256(request.password.encode()).hexdigest()

    if user_data["password_hash"] != password_hash:
        raise HTTPException(status_code=401, detail="Invalid password")

    return {
        "message": "Login successful",
        "user_id": user_data["id"],
        "email": user_data["email"]
    }


# -------------------------
# Generate API Key
# -------------------------

@router.post("/generate-api-key")
def create_api_key(request: ApiKeyRequest):

    user = supabase.table("users").select("*").eq("email", request.email).execute()

    if not user.data:
        return {"error": "User not found"}

    user_id = user.data[0]["id"]

    api_key = generate_api_key()

    supabase.table("api_keys").insert({
        "user_id": user_id,
        "key": api_key
    }).execute()

    return {"api_key": api_key}