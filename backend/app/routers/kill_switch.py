from fastapi import APIRouter, Depends, HTTPException
from app.services.auth import require_admin
from app.services.kill_switch import set_kill_switch, get_kill_switch

router = APIRouter()

@router.post("/enable")
def enable_kill_switch(user=Depends(require_admin)):
    set_kill_switch(True)
    return {"status": "Kill switch enabled"}

@router.post("/disable")
def disable_kill_switch(user=Depends(require_admin)):
    set_kill_switch(False)
    return {"status": "Kill switch disabled"}

@router.get("/status")
def kill_switch_status():
    return {"enabled": get_kill_switch()}
