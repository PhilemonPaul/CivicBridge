import ollama
import json 
from backend.app.schemas.complaint import ComplaintAnalysis

def analyze_complaint(complaint: str):

    response = ollama.chat(
        model="qwen:4b",
        format="json",
        messages=[
            {
                "role": "system",
                "content": """
                You are CivicBridge AI.

                Analyze the citizen's grievance.

                Return a JSON object with these fields:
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

    # Using the ComplaintAnalysis we can determine the type of complaint
    analysis = ComplaintAnalysis.model_validate_json(
        response.message.content
    )

    return analysis.model_dump()