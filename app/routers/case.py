from fastapi import APIRouter, Depends
from app.database import get_db
from app.models.case import Case
from app.dependencies import verify_headers

router = APIRouter()

@router.post("/cases")
async def create_case(case: Case, db=Depends(get_db), role=Depends(verify_headers)):
    await db.cases.insert_one(case.dict())
    return {"message": "Case created"}