# from fastapi import APIRouter
# from pydantic import BaseModel
# from app import state

# router = APIRouter()

# # In-memory state (props-like)
# current_domain = None

# class WarmupStartRequest(BaseModel):
#     domain: str

# @router.post("/warmup/start")
# def start_warmup(request: WarmupStartRequest):
#     global current_domain
#     current_domain = request.domain

#     return {
#         "message": f"Warm-up started for {current_domain}"
#     }

# @router.get("/warmup/status")
# def warmup_status():
#     if not state.current_domain:
#         return {
#             "status": "not_started",
#             "emails_sent_today": 0
#         }

#     return {
#         "domain": state.current_domain,
#         "emails_sent_today": state.emails_sent_today,
#         "status": "active"
#     }


from fastapi import APIRouter
from pydantic import BaseModel
from app import state

router = APIRouter()

class WarmupStartRequest(BaseModel):
    domain: str

@router.post("/warmup/start")
def start_warmup(request: WarmupStartRequest):
    state.current_domain = request.domain
    return {
        "message": f"Warm-up started for {state.current_domain}"
    }
    

@router.get("/warmup/status")
def warmup_status():
    if not state.current_domain:
        return {
            "status": "not_started",
            "emails_sent_today": 0
        }

    return {
        "domain": state.current_domain,
        "emails_sent_today": state.emails_sent_today,
        "total_emails_sent": state.total_emails_sent,
        "status": "active"
    }
