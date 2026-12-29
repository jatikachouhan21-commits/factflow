from pydantic import BaseModel

class FactRequest(BaseModel):
    claim: str


class FactResponse(BaseModel):
    claim: str
    verdict: str
    confidence: int 