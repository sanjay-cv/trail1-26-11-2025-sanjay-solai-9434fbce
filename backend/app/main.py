from fastapi import FastAPI, Depends, HTTPException, status, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer
from starlette.responses import JSONResponse
from app.routers import leads, opportunities, proposals, roi_models, agents, audit, users, kill_switch
from app.services.auth import get_current_user, get_current_active_user
from app.services.kill_switch import check_kill_switch

app = FastAPI(title="SalesIQ API", version="1.0")

origins = ["*"]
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
app.include_router(kill_switch.router, prefix="/api/kill-switch", tags=["kill-switch"])

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    return JSONResponse(status_code=500, content={"detail": str(exc)})
