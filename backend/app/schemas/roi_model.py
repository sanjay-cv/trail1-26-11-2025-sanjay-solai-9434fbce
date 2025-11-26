from pydantic import BaseModel
from typing import Dict

class ROIModel(BaseModel):
    roiModelId: str
    accountId: str
    version: str
    modelBlob: str
    validated: bool

class ROIModelCreateRequest(BaseModel):
    accountId: str
    inputParams: Dict
    agent: str
