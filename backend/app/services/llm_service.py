import ollama

def analyze_complaint(complaint:str)->str:

    response=ollama.chat(
        model="qwen:4b",
        messages=[
            {
                "role": "system",
                "content": """
                You are CivicBridge AI, a citizen grievance
                assistant.

                Analyze the citizen's complaint.
                Explain the main issue in simple English.
                Do not invent government policies or procedures.
                """
            },
            {
                "role": "user",
                "content": complaint
            }
        ]
    )
    return "Complaint received: "+response.message.content
