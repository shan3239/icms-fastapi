from pydantic import BaseModel
from typing import List, Literal

class Agent(BaseModel):
    agent_id: str
    name: str
    rank: Literal["Junior", "Senior", "Chief"]
    department: str
    status: Literal["Active", "Inactive"]
    skills: List[str]