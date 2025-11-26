kill_switch_state = {"enabled": False}

def set_kill_switch(enabled: bool):
    kill_switch_state["enabled"] = enabled

def get_kill_switch():
    return kill_switch_state["enabled"]

def check_kill_switch():
    if kill_switch_state["enabled"]:
        from fastapi import HTTPException
        raise HTTPException(status_code=503, detail="Agentic automation is currently disabled by admin.")
