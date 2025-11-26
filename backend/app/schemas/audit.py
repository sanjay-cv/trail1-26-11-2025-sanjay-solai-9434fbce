from pydantic import BaseModel
from typing import Dict

class AuditLog(BaseModel):
    actor: str
    action: str
    timestamp: str
    context: Dict
