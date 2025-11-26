from fastapi import APIRouter, HTTPException, Body, Depends, Request
from src.models.schemas import ROIModel
from src.auth import get_current_user
from src.db.neo4j import get_driver
from typing import Optional
from datetime import date

router = APIRouter()

class CreateROIModelRequest(BaseModel):
    accountId: str
    inputParams: dict
    agent: Optional[dict]

@router.post("/")
def create_roi_model(req: CreateROIModelRequest, current=Depends(get_current_user), request: Request = None):
    roi_id = f"roi{date.today().strftime('%Y%m%d')}"
    # Simulate ROI calculation
    output_url = f"/docs/roi/{roi_id}.xlsx"
    validation_trace = ["Inputs validated", "ROI calculated"]
    with get_driver().session() as session:
        session.run(
            """
            MATCH (a:Account {accountId: $accountId})
            CREATE (rm:ROIModel {roiModelId: $roiId, version: 'v1.0', modelBlob: $outputUrl, validated: true, status: 'Completed', outputUrl: $outputUrl})
            CREATE (rm)-[:FOR_ACCOUNT]->(a)
            """,
            accountId=req.accountId,
            roiId=roi_id,
            outputUrl=output_url
        )
    return {"roiModelId": roi_id, "status": "Completed", "outputUrl": output_url, "validationTrace": validation_trace}

@router.get("/{id}", response_model=ROIModel)
def get_roi_model(id: str, current=Depends(get_current_user), request: Request = None):
    with get_driver().session() as session:
        result = session.run("MATCH (rm:ROIModel {roiModelId: $id}) RETURN rm", id=id)
        record = result.single()
        if not record:
            raise HTTPException(404, "ROI Model not found")
        rm = record["rm"]
        return ROIModel(
            roiModelId=rm["roiModelId"],
            accountId="acme001",  # For demo
            version=rm["version"],
            modelBlob=rm["modelBlob"],
            validated=rm["validated"],
            status=rm.get("status", "Completed"),
            outputUrl=rm.get("outputUrl", None),
            validationTrace=["Inputs validated", "ROI calculated"]
        )
