from fastapi import FastAPI
from app.routers import agent, case, report

app = FastAPI()

app.include_router(agent.router)
app.include_router(case.router)
app.include_router(report.router)