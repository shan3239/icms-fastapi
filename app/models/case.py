from pydantic import BaseModel
from typing import List, Literal
from datetime import datetime

class Case(BaseModel):
    case_id: str
    title: str
    description: str
    priority: Literal["Low", "Medium", "High", "Critical"]
    status: Literal["Open", "In Progress", "Closed"]
    assigned_agents: List[str]
    tags: List[str]
    created_at: datetime