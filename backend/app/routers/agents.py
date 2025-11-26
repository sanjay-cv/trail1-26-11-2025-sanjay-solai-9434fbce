from fastapi import APIRouter, Depends, HTTPException, Body
from app.schemas.agent import AgentInvokeRequest, AgentInvokeResponse, AgentActivity
from app.services.auth import get_current_active_user
from app.services.agents import invoke_agent, get_agent_activity

router = APIRouter()

@router.post("/invoke", response_model=AgentInvokeResponse)
def invoke_agent_api(
    req: AgentInvokeRequest = Body(...),
    user=Depends(get_current_active_user)
):
    output, trace, confidence = invoke_agent(req.agentType, req.input, req.context)
    return AgentInvokeResponse(runId="run123", output=output, trace=trace, confidence=confidence)

@router.get("/activity", response_model=list[AgentActivity])
def list_agent_activity(user=Depends(get_current_active_user)):
    return get_agent_activity()
