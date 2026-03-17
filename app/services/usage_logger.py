from app.database import supabase

def log_usage(api_key_id, endpoint):
    supabase.table("usage_logs").insert({
        "api_key_id": api_key_id,
        "endpoint": endpoint
    }).execute()