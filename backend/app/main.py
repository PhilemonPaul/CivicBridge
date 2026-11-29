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
def analyze(request:ComplaintRequest):
    result=analyze_complaint(request.complaint)
    return {
        "complaint":request.complaint,
        "analysis":result
    }
