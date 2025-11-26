from fastapi import APIRouter, Depends, HTTPException, status, Query, Body
from typing import List, Optional
from app.schemas.lead import Lead, LeadQualifyRequest, LeadQualifyResponse, LeadEscalateRequest, LeadEscalateResponse
from app.services.auth import get_current_active_user
from app.services.db import get_neo4j_driver
from app.services.audit import log_event
from app.services.agents import ai_lead_qualifier
from app.services.escalation import escalate_lead

router = APIRouter()

@router.get("/", response_model=List[Lead])
def list_leads(
    status: Optional[str] = Query(None),
    assignedTo: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(20, le=100),
    user=Depends(get_current_active_user),
    driver=Depends(get_neo4j_driver),
    tenant_id: str = Depends(lambda: "siq")
):
    session = driver.session()
    skip = (page - 1) * limit
    query = "MATCH (l:Lead)-[:BELONGS_TO]->(t:Tenant {tenantId: $tenant_id})"
    params = {"tenant_id": tenant_id}
    if status:
        query += " WHERE l.status = $status"
        params["status"] = status
    query += " RETURN l SKIP $skip LIMIT $limit"
    params["skip"] = skip
    params["limit"] = limit
    result = session.run(query, **params)
    leads = [Lead(**r["l"]) for r in result]
    session.close()
    return leads

@router.post("/{leadId}/qualify", response_model=LeadQualifyResponse)
def qualify_lead(
    leadId: str,
    req: LeadQualifyRequest = Body(...),
    user=Depends(get_current_active_user),
    driver=Depends(get_neo4j_driver),
    tenant_id: str = Depends(lambda: "siq")
):
    session = driver.session()
    lead = session.run(
        "MATCH (l:Lead {leadId: $leadId})-[:BELONGS_TO]->(t:Tenant {tenantId: $tenant_id}) RETURN l",
        leadId=leadId, tenant_id=tenant_id
    ).single()
    if not lead:
        session.close()
        raise HTTPException(status_code=404, detail="Lead not found")
    lead_data = lead["l"]
    score, trace = ai_lead_qualifier(lead_data, req.agent, req.confidenceThreshold)
    if score >= req.confidenceThreshold:
        session.run(
            "MATCH (l:Lead {leadId: $leadId}) SET l.status = 'Qualified', l.qualificationScore = $score",
            leadId=leadId, score=score
        )
        status_str = "Qualified"
    else:
        status_str = "PendingHumanReview"
    log_event(user, f"Lead {leadId} qualified by agent {req.agent}", leadId=leadId)
    session.close()
    return LeadQualifyResponse(status=status_str, score=score, agentTrace=trace)

@router.post("/{leadId}/escalate", response_model=LeadEscalateResponse)
def escalate_lead_api(
    leadId: str,
    req: LeadEscalateRequest = Body(...),
    user=Depends(get_current_active_user),
    driver=Depends(get_neo4j_driver),
    tenant_id: str = Depends(lambda: "siq")
):
    escalation_id = escalate_lead(leadId, req.reason, user)
    log_event(user, f"Lead {leadId} escalated: {req.reason}", leadId=leadId)
    return LeadEscalateResponse(status="PendingHumanReview", escalationId=escalation_id)
