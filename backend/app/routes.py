from fastapi import APIRouter
from app.models import FactRequest, FactResponse
from app.services import check_fact

router = APIRouter()

@router.post("/fact-check", response_model=FactResponse)
def fact_check(request: FactRequest):
    result = check_fact(request.claim)
    return result 