from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter()

class DemoRequest(BaseModel):
    question: str = Field(min_length=3, max_length=2000)
    module: str = Field(default="general", max_length=50)

@router.get("/status", tags=["system"])
def api_status():
    return {"status": "ready", "mode": "prototype", "data": "demo-only"}

@router.post("/demo/analyze", tags=["demo"])
def demo_analyze(payload: DemoRequest):
    """Safe placeholder. Connect an authenticated AI service in the next phase."""
    return {
        "status": "received",
        "module": payload.module,
        "message": "Request received by the prototype API. AI processing is not connected yet.",
        "input_length": len(payload.question),
        "data_classification": "DEMO INPUT - DO NOT SUBMIT CONFIDENTIAL DATA",
    }
