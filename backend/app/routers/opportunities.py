from fastapi import APIRouter, Depends, HTTPException, Query, Body
from typing import List, Optional
from app.schemas.opportunity import Opportunity, OpportunityAdvanceRequest
from app.services.auth import get_current_active_user
from app.services.db import get_neo4j_driver
from app.services.audit import log_event

router = APIRouter()

@router.get("/", response_model=List[Opportunity])
def list_opportunities(
    stage: Optional[str] = Query(None),
    owner: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(20, le=100),
    user=Depends(get_current_active_user),
    driver=Depends(get_neo4j_driver),
    tenant_id: str = Depends(lambda: "siq")
):
    session = driver.session()
    skip = (page - 1) * limit
    query = "MATCH (o:Opportunity)-[:BELONGS_TO]->(t:Tenant {tenantId: $tenant_id})"
    params = {"tenant_id": tenant_id}
    if stage:
        query += " WHERE o.stage = $stage"
        params["stage"] = stage
    query += " RETURN o SKIP $skip LIMIT $limit"
    params["skip"] = skip
    params["limit"] = limit
    result = session.run(query, **params)
    opportunities = [Opportunity(**r["o"]) for r in result]
    session.close()
    return opportunities

@router.get("/{id}", response_model=Opportunity)
def get_opportunity(
    id: str,
    user=Depends(get_current_active_user),
    driver=Depends(get_neo4j_driver),
    tenant_id: str = Depends(lambda: "siq")
):
    session = driver.session()
    result = session.run(
        "MATCH (o:Opportunity {opportunityId: $id})-[:BELONGS_TO]->(t:Tenant {tenantId: $tenant_id}) RETURN o",
        id=id, tenant_id=tenant_id
    ).single()
    if not result:
        session.close()
        raise HTTPException(status_code=404, detail="Opportunity not found")
    opportunity = Opportunity(**result["o"])
    session.close()
    return opportunity

@router.post("/{id}/advance")
def advance_opportunity(
    id: str,
    req: OpportunityAdvanceRequest = Body(...),
    user=Depends(get_current_active_user),
    driver=Depends(get_neo4j_driver),
    tenant_id: str = Depends(lambda: "siq")
):
    session = driver.session()
    session.run(
        "MATCH (o:Opportunity {opportunityId: $id}) SET o.stage = $nextStage",
        id=id, nextStage=req.nextStage
    )
    log_event(user, f"Opportunity {id} advanced to {req.nextStage}", opportunityId=id)
    session.close()
    return {"status": "ok"}
