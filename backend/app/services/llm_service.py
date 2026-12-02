import json 
import ollama
from pydantic import ValidationError
from backend.app.schemas.complaint import ComplaintAnalysis

def analyze_complaint(complaint: str):

    for attempt in range(2):

        response = ollama.chat(
            model="qwen:4b",
            format="json",
            messages=[
                {
                    "role": "system",
                    "content": """
                    You are CivicBridge AI.

                    Analyze the citizen's grievance.

                    Return JSON with these fields:
                    - category
                    - summary
                    - urgency
                    - suggested_department

                    Allowed categories:
                    Electricity, Water, Pension, Roads,
                    Sanitation, Ration, Other.

                    Urgency must be Low, Medium, or High.

                    Do not invent government rules.
                    If the department is unclear, use Unknown.
                    Return only valid JSON.
                    """
                },
                {
                    "role": "user",
                    "content": complaint
                }
            ]
        )

        try:
            analysis = ComplaintAnalysis.model_validate_json(
                response.message.content
            )

            return analysis.model_dump()

        except ValidationError:
            if attempt == 1:
                raise ValueError(
                    "AI could not generate a valid complaint analysis."
                )

    raise ValueError("Complaint analysis failed.")