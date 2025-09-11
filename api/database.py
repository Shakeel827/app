# api/database.py
import os
from supabase import create_client, Client

SUPABASE_URL = "https://uuetlswoxzxzvmrenaxd.supabase.co"
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def get_all_jobs():
    response = supabase.table("jobs").select("*").execute()
    if response.error:
        raise Exception(response.error.message)
    
    return [
        (
            row["id"],
            row["title"],
            row["company"],
            row.get("location", ""),
            row.get("job_type", ""),
            row.get("description", ""),
            row.get("application_link", ""),
            row.get("created_at", "")
        )
        for row in response.data
    ]
