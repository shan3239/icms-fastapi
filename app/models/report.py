from pydantic import BaseModel
from typing import Literal
from datetime import datetime

class Report(BaseModel):
    report_id: str
    case_id: str
    agent_id: str
    content: str
    classification: Literal["Confidential", "Secret", "Top Secret"]
    created_at: datetime