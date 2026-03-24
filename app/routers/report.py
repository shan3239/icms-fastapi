from fastapi import APIRouter, Depends
from app.database import get_db
from app.models.report import Report
from app.dependencies import verify_headers

router = APIRouter()

@router.post("/reports")
async def create_report(report: Report, db=Depends(get_db), role=Depends(verify_headers)):
    await db.reports.insert_one(report.dict())
    return {"message": "Report created"}