from typing import Optional, List
from app.schemas.audit import AuditLog
import datetime

audit_log_store = []

def log_event(user, action, **kwargs):
    entry = AuditLog(
        actor=user.userId if hasattr(user, 'userId') else str(user),
        action=action,
        timestamp=datetime.datetime.utcnow().isoformat(),
        context=kwargs
    )
    audit_log_store.append(entry)

def get_audit_logs(user: Optional[str], actionType: Optional[str], timestamp: Optional[str]) -> List[AuditLog]:
    results = audit_log_store
    if user:
        results = [a for a in results if a.actor == user]
    if actionType:
        results = [a for a in results if actionType in a.action]
    if timestamp:
        results = [a for a in results if a.timestamp.startswith(timestamp)]
    return results
