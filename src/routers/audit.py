from fastapi import APIRouter, Query, Depends
from src.models.schemas import AuditLogEntry
from src.auth import get_current_user
from datetime import datetime
from typing import List, Optional

router = APIRouter()

# Dummy in-memory audit log
AUDIT_LOG = [
    AuditLogEntry(id="1", userId="u123", actionType="LeadQualified", timestamp=datetime.now(), context={}),
    AuditLogEntry(id="2", userId="u124", actionType="ProposalApproved", timestamp=datetime.now(), context={})
]

@router.get("/", response_model=List[AuditLogEntry])
def get_audit(user: Optional[str] = Query(None), actionType: Optional[str] = Query(None), current=Depends(get_current_user)):
    results = AUDIT_LOG
    if user:
        results = [a for a in results if a.userId == user]
    if actionType:
        results = [a for a in results if a.actionType == actionType]
    return results
