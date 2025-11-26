from fastapi import APIRouter, HTTPException, Body, Depends, Request
from src.models.schemas import Proposal, ProposalVersion
from src.auth import get_current_user
from src.db.neo4j import get_driver
from typing import List, Optional
from datetime import date

router = APIRouter()

class CreateProposalRequest(BaseModel):
    opportunityId: str
    products: List[dict]
    templateId: Optional[str]
    agent: Optional[dict]

@router.post("/")
def create_proposal(req: CreateProposalRequest, current=Depends(get_current_user), request: Request = None):
    # Simulate proposal generation
    proposal_id = f"p{date.today().strftime('%Y%m%d')}"
    with get_driver().session() as session:
        session.run(
            """
            MATCH (o:Opportunity {opportunityId: $opptyId})
            CREATE (pr:Proposal {proposalId: $pid, opportunityId: $opptyId, createdAt: date(), status: 'Draft', amount: $amount})
            CREATE (ag:Agent {agentId: $agentId, type: $agentType, name: $agentName})
            CREATE (ag)-[:GENERATED]->(pr)
            CREATE (pr)-[:FOR_OPPORTUNITY]->(o)
            """,
            opptyId=req.opportunityId,
            pid=proposal_id,
            amount=sum([p["quantity"] * p["unitPrice"] for p in req.products]),
            agentId=req.agent.get("agentId", "ag2") if req.agent else "ag2",
            agentType=req.agent.get("type", "Proposal Generator") if req.agent else "Proposal Generator",
            agentName=req.agent.get("name", "Proposal Generator Agent") if req.agent else "Proposal Generator Agent"
        )
    return {"proposalId": proposal_id, "status": "Draft", "previewUrl": f"/api/proposals/{proposal_id}/preview"}

@router.get("/{id}", response_model=Proposal)
def get_proposal(id: str, current=Depends(get_current_user), request: Request = None):
    with get_driver().session() as session:
        result = session.run("MATCH (pr:Proposal {proposalId: $id}) RETURN pr", id=id)
        record = result.single()
        if not record:
            raise HTTPException(404, "Proposal not found")
        pr = record["pr"]
        # Dummy version history
        version_history = [ProposalVersion(version="v1", createdAt=date.today(), documentUrl=f"/docs/{id}.pdf")]
        return Proposal(
            proposalId=pr["proposalId"],
            opportunityId=pr.get("opportunityId", ""),
            createdAt=pr["createdAt"],
            status=pr["status"],
            amount=pr["amount"],
            versionHistory=version_history,
            generatedBy="ag2"
        )

@router.post("/{id}/approve")
def approve_proposal(id: str, current=Depends(get_current_user)):
    if current.role not in ["Manager", "Admin"]:
        raise HTTPException(403, "Insufficient role")
    with get_driver().session() as session:
        session.run("MATCH (pr:Proposal {proposalId: $id}) SET pr.status='Approved'", id=id)
    return {"status": "Approved"}

class ExportRequest(BaseModel):
    format: str

@router.post("/{id}/export")
def export_proposal(id: str, req: ExportRequest, current=Depends(get_current_user)):
    with get_driver().session() as session:
        result = session.run("MATCH (pr:Proposal {proposalId: $id}) RETURN pr.status as status", id=id)
        record = result.single()
        if not record:
            raise HTTPException(404, "Proposal not found")
        if record["status"] != "Approved":
            raise HTTPException(400, "Proposal must be approved before export")
    # Simulate export
    return {"downloadUrl": f"/docs/{id}.{req.format}"}
