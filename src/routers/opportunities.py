from fastapi import APIRouter, Query, Depends, HTTPException, Body, Request
from src.models.schemas import Opportunity, ProductRef
from src.auth import get_current_user
from src.db.neo4j import get_driver
from typing import List, Optional
from datetime import date

router = APIRouter()

def opportunity_node_to_model(node, products=None, proposals=None):
    props = dict(node)
    props["opportunityId"] = props.get("opportunityId")
    props["products"] = products or []
    props["proposals"] = proposals or []
    return Opportunity(**props)

@router.get("/", response_model=List[Opportunity])
def list_opportunities(stage: Optional[str] = Query(None), owner: Optional[str] = Query(None), page: int = 1, limit: int = 20, current=Depends(get_current_user), request: Request = None):
    tenant_id = request.headers.get("X-Tenant-ID", "siq")
    query = "MATCH (o:Opportunity)-[:OWNED_BY]->(u:User)-[:BELONGS_TO]->(:Tenant {tenantId: $tenant_id}) "
    params = {"tenant_id": tenant_id}
    if stage:
        query += "WHERE o.stage = $stage "
        params["stage"] = stage
    query += "RETURN o SKIP $skip LIMIT $limit"
    params["skip"] = (page-1)*limit
    params["limit"] = limit
    with get_driver().session() as session:
        result = session.run(query, **params)
        opportunities = [opportunity_node_to_model(r["o"]) for r in result]
    return opportunities

@router.get("/{id}", response_model=Opportunity)
def get_opportunity(id: str, current=Depends(get_current_user), request: Request = None):
    with get_driver().session() as session:
        result = session.run("MATCH (o:Opportunity {opportunityId: $id})-[:HAS_PRODUCT]->(p:Product) RETURN o, collect({productId: p.productId, quantity: 1, unitPrice: p.price}) as products", id=id)
        record = result.single()
        if not record:
            raise HTTPException(404, "Opportunity not found")
        o = record["o"]
        products = record["products"]
        # Get proposals
        prop_result = session.run("MATCH (o:Opportunity {opportunityId: $id})<-[:FOR_OPPORTUNITY]-(pr:Proposal) RETURN pr.proposalId as pid", id=id)
        proposals = [r["pid"] for r in prop_result]
        return opportunity_node_to_model(o, products=products, proposals=proposals)

class AdvanceRequest(BaseModel):
    nextStage: str

@router.post("/{id}/advance")
def advance_opportunity(id: str, req: AdvanceRequest, current=Depends(get_current_user)):
    with get_driver().session() as session:
        session.run("MATCH (o:Opportunity {opportunityId: $id}) SET o.stage=$stage", id=id, stage=req.nextStage)
    return {"status": "ok", "stage": req.nextStage}
