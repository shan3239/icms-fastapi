from fastapi import Header, HTTPException
import os
from dotenv import load_dotenv

load_dotenv()

def verify_headers(
    x_agency_key: str = Header(...),
    x_agent_rank: str = Header(...)
):
    if x_agency_key != os.getenv("AGENCY_KEY"):
        raise HTTPException(status_code=401, detail="Invalid Agency Key")

    return x_agent_rank