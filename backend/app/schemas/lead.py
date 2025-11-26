from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List

class Lead(BaseModel):
    leadId: str
    name: str
    email: EmailStr
    status: str
    qualificationScore: Optional[float] = None
    assignedTo: Optional[str] = None
    agentActions: Optional[list] = []

class LeadQualifyRequest(BaseModel):
    agent: str
    confidenceThreshold: float
    notes: Optional[str] = None

class LeadQualifyResponse(BaseModel):
    status: str
    score: float
    agentTrace: List[str]

class LeadEscalateRequest(BaseModel):
    reason: str

class LeadEscalateResponse(BaseModel):
    status: str
    escalationId: str
