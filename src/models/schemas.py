from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional, Any
from datetime import date, datetime

class AgentAction(BaseModel):
    agentId: str
    trace: Optional[list] = []

class Lead(BaseModel):
    leadId: str
    name: str
    email: EmailStr
    status: str
    qualificationScore: Optional[float] = None
    assignedTo: Optional[str] = None
    agentActions: Optional[List[AgentAction]] = []

class ProductRef(BaseModel):
    productId: str
    quantity: int
    unitPrice: float

class Opportunity(BaseModel):
    opportunityId: str
    accountId: str
    stage: str
    value: float
    closeDate: date
    owner: str
    products: List[ProductRef]
    proposals: Optional[List[str]] = []

class ProposalVersion(BaseModel):
    version: str
    createdAt: date
    documentUrl: Optional[str]

class Proposal(BaseModel):
    proposalId: str
    opportunityId: str
    createdAt: date
    status: str
    amount: float
    versionHistory: Optional[List[ProposalVersion]] = []
    generatedBy: Optional[str]

class ROIModel(BaseModel):
    roiModelId: str
    accountId: str
    version: str
    modelBlob: str
    validated: bool
    status: str
    outputUrl: Optional[str]
    validationTrace: Optional[list] = []

class User(BaseModel):
    userId: str
    name: str
    role: str
    email: EmailStr

class AuditLogEntry(BaseModel):
    id: str
    userId: str
    actionType: str
    timestamp: datetime
    context: Optional[Any]
