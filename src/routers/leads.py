from fastapi import APIRouter, HTTPException, Query, Body, Depends, status, Request
from src.models.schemas import Lead, AgentAction
from src.auth import get_current_user
from src.db.neo4j import get_driver
from typing import List, Optional

router = APIRouter()

def lead_node_to_model(node, agent_actions=None):
    props = dict(node)
    props["leadId"] = props.get("leadId")
    props["agentActions"] = agent_actions or []
    return Lead(**props)

@router.get("/", response_model=List[Lead])
def list_leads(status: Optional[str] = Query(None), assignedTo: Optional[str] = Query(None), page: int = 1, limit: int = 20, current=Depends(get_current_user), request: Request = None):
    tenant_id = request.headers.get("X-Tenant-ID", "siq")
    query = "MATCH (a:Account)-[:HAS_LEAD]->(l:Lead)-[:BELONGS_TO]->(:Tenant {tenantId: $tenant_id}) "
    params = {"tenant_id": tenant_id}
    if status:
        query += "WHERE l.status = $status "
        params["status"] = status
    query += "RETURN l SKIP $skip LIMIT $limit"
    params["skip"] = (page-1)*limit
    params["limit"] = limit
    with get_driver().session() as session:
        result = session.run(query, **params)
        leads = [lead_node_to_model(r["l"]) for r in result]
    return leads

class QualifyRequest(AgentAction):
    confidenceThreshold: float = 0.8
    notes: Optional[str] = None

@router.post("/{leadId}/qualify")
def qualify_lead(leadId: str, req: QualifyRequest = Body(...), current=Depends(get_current_user), request: Request = None):
    # Simulate agent qualification
    # In production, invoke agent orchestrator
    score = 0.85  # Dummy score
    agent_trace = ["Lead profile embedded", "Score computed: 0.85"]
    # Update lead status in Neo4j
    with get_driver().session() as session:
        session.run("MATCH (l:Lead {leadId: $leadId}) SET l.status='Qualified', l.qualificationScore=$score", leadId=leadId, score=score)
    return {"status": "Qualified", "score": score, "agentTrace": agent_trace}

class EscalateRequest(BaseModel):
    reason: str

@router.post("/{leadId}/escalate")
def escalate_lead(leadId: str, req: EscalateRequest, current=Depends(get_current_user), request: Request = None):
    # Simulate escalation
    escalation_id = f"esc_{leadId}"
    # In production, log escalation event
    return {"status": "PendingHumanReview", "escalationId": escalation_id}
