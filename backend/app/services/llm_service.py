import ollama
import json 

def analyze_complaint(complaint:str)->str:

    response=ollama.chat(
        model="qwen:4b",
        format="json",
        messages=[
            {
                "role": "system",
                "content": """
                You are CivicBridge AI, a citizen grievance
                classification assistant.

                Analyze the citizen's complaint and return JSON
                with exactly these fields:

                {
                    "category": "complaint category",
                    "summary": "short explanation of the issue",
                    "urgency": "Low, Medium, or High",
                    "suggested_department": "provisional department suggestion"
                }

                Allowed categories:
                Electricity, Water, Pension, Roads,
                Sanitation, Ration, Other.

                Do not invent government rules.
                If the department is unclear, return "Unknown".
                Return only valid JSON.
                """
            },
            {
                "role": "user",
                "content": complaint
            }
        ]
    )
    result=json.loads(response.message.content)
    return result
