from fastapi import FastAPI
from pydantic import BaseModel,Field
from backend.app.services.llm_service import analyze_complaint

app=FastAPI(title="CivicBridge AI")

class ComplaintRequest(BaseModel):
    complaint:str =Field(
        min_length=10,
        max_length=1000,
        description="Citizen's grievance or complaint"
    )

@app.get("/")
def home():
    return {"message":"Welcome to CivicBridge AI"}

@app.post("/analyze")
def analyze(request: ComplaintRequest):

    try:
        result = analyze_complaint(request.complaint)

        return {
            "complaint": request.complaint,
            "analysis": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=502,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="AI service is currently unavailable."
        )
