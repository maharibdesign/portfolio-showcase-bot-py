import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL: str = os.environ.get("SUPABASE_URL")
SUPABASE_KEY: str = os.environ.get("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    print("Error: Supabase URL or Key not found in environment variables. Ensure .env or Vercel config is set.")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def _log_error(context: str, error_details: any):
    print(f"[Supabase Error - {context}]: {error_details}")

async def is_user_registered(telegram_id: int) -> bool | None:
    try:
        response = supabase.table("registrations").select("telegram_id").eq("telegram_id", telegram_id).execute()
        return bool(response.data)
    except Exception as e:
        _log_error("is_user_registered", e)
        return None

async def register_user(user_data: dict) -> dict | None:
    try:
        response = supabase.table("registrations").insert(user_data).execute()
        if response.data:
            return response.data[0]
        return None
    except Exception as e:
        _log_error("register_user", e)
        return None

async def get_registered_user_count() -> int | None:
    try:
        response = supabase.table("registrations").select("count", head=True).execute()
        return response.count
    except Exception as e:
        _log_error("get_registered_user_count", e)
        return None

async def get_registered_users_list() -> list[dict] | None:
    try:
        response = supabase.table("registrations").select("telegram_id, username").execute()
        return response.data
    except Exception as e:
        _log_error("get_registered_users_list", e)
        return None

async def log_admin_action(log_data: dict) -> dict | None:
    try:
        response = supabase.table("admin_logs").insert(log_data).execute()
        if response.data:
            return response.data[0]
        return None
    except Exception as e:
        _log_error("log_admin_action", e)
        return None