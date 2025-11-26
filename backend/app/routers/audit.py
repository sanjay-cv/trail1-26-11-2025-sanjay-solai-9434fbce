from fastapi import APIRouter, Depends, Query
from typing import List, Optional
from app.schemas.audit import AuditLog
from app.services.auth import get_current_active_user
from app.services.audit import get_audit_logs

router = APIRouter()

@router.get("/", response_model=List[AuditLog])
def list_audit_logs(
    user: Optional[str] = Query(None),
    actionType: Optional[str] = Query(None),
    timestamp: Optional[str] = Query(None),
    current_user=Depends(get_current_active_user)
):
    return get_audit_logs(user, actionType, timestamp)
