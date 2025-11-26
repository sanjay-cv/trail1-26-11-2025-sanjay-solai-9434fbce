from pydantic import BaseModel
from typing import List, Optional

class ProductRef(BaseModel):
    productId: str
    quantity: int
    unitPrice: float

class Opportunity(BaseModel):
    opportunityId: str
    accountId: str
    stage: str
    value: float
    closeDate: str
    owner: str
    products: List[ProductRef] = []
    proposals: List[str] = []

class OpportunityAdvanceRequest(BaseModel):
    nextStage: str
