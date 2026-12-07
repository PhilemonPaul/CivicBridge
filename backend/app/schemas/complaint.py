from pydantic import BaseModel, Field
from typing import Literal

class ComplaintAnalysis(BaseModel):

    category: Literal[
        "Electricity",
        "Water",
        "Pension",
        "Road & Traffic",
        "Sanitation",
        "Ration",
        "Other"
    ]

    summary: str

    urgency: Literal["Low", "Medium", "High"]

    suggested_department: str