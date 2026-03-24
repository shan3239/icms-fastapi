from fastapi import APIRouter, Depends, HTTPException
from app.database import get_db
from app.models.agent import Agent
from app.dependencies import verify_headers

router = APIRouter()

@router.post("/agents")
async def create_agent(agent: Agent, db=Depends(get_db), role=Depends(verify_headers)):
    if role == "Junior":
        raise HTTPException(status_code=403)

    await db.agents.insert_one(agent.dict())
    return {"message": "Agent created"}