from fastapi import HTTPException
from app.database import supabase


def verify_api_key(api_key: str):

    if not api_key:
        raise HTTPException(status_code=401, detail="Missing API key")

    result = (
        supabase.table("api_keys")
        .select("*")
        .eq("key", api_key)
        .eq("is_active", True)
        .execute()
    )

    if not result.data:
        raise HTTPException(status_code=401, detail="Invalid API key")

    return result.data[0]