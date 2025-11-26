from fastapi import FastAPI, Depends, HTTPException, status, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer
from src.routers import leads, opportunities, proposals, roi_models, agents, audit, users
from src.auth import get_current_user

app = FastAPI(title="SalesIQ API", version="1.0.0")

origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://127.0.0.1:3000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(leads.router, prefix="/api/leads", tags=["leads"])
app.include_router(opportunities.router, prefix="/api/opportunities", tags=["opportunities"])
app.include_router(proposals.router, prefix="/api/proposals", tags=["proposals"])
app.include_router(roi_models.router, prefix="/api/roi-models", tags=["roi-models"])
app.include_router(agents.router, prefix="/api/agents", tags=["agents"])
app.include_router(audit.router, prefix="/api/audit", tags=["audit"])

@app.get("/api/health")
def health():
    return {"status": "ok"}
