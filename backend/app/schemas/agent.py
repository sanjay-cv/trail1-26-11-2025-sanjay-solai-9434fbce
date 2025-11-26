from pydantic import BaseModel
from typing import Any, List

class AgentInvokeRequest(BaseModel):
    agentType: str
    input: Any
    context: dict

class AgentInvokeResponse(BaseModel):
    runId: str
    output: Any
    trace: List[str]
    confidence: float

class AgentActivity(BaseModel):
    agentId: str
    task: str
    status: str
    confidence: float
