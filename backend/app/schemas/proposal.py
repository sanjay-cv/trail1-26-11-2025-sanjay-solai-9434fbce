from pydantic import BaseModel
from typing import List, Optional

class Proposal(BaseModel):
    proposalId: str
    opportunityId: str
    createdAt: str
    status: str
    amount: float
    versionHistory: List[dict] = []
    generatedBy: str

class ProposalCreateRequest(BaseModel):
    opportunityId: str
    products: List[dict]
    templateId: str
    agent: str

class ProposalApproveRequest(BaseModel):
    pass

class ProposalExportRequest(BaseModel):
    format: str  # pdf or xlsx
