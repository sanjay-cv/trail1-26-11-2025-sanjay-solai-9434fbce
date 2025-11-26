from fastapi import APIRouter, HTTPException, Body, Depends, Request
from src.auth import get_current_user
from typing import Any, Dict

router = APIRouter()

class AgentInvokeRequest(BaseModel):
    agentType: str
    input: Any
    context: dict

@router.post("/invoke")
def invoke_agent(req: AgentInvokeRequest, current=Depends(get_current_user)):
    # Simulate agent invocation
    run_id = f"run_{req.agentType}_001"
    output = {"result": "Agent output for type %s" % req.agentType}
    trace = ["Agent started", "Agent completed"]
    confidence = 0.95
    return {"runId": run_id, "output": output, "trace": trace, "confidence": confidence}

@router.get("/activity")
def agent_activity(current=Depends(get_current_user)):
    # Dummy agent activity
    return [
        {"agentId": "ag1", "type": "Lead Qualifier", "status": "idle"},
        {"agentId": "ag2", "type": "Proposal Generator", "status": "completed"}
    ]
