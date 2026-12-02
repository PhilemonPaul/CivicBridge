import pytest

from pydantic import ValidationError
from backend.app.schemas.complaint import ComplaintAnalysis


def test_valid_complaint_analysis():

    data = {
        "category": "Electricity",
        "summary": "Electricity supply has been interrupted.",
        "urgency": "High",
        "suggested_department": "Electricity Department"
    }

    result = ComplaintAnalysis(**data)

    assert result.category == "Electricity"
    assert result.urgency == "High"


def test_invalid_urgency():

    data = {
        "category": "Electricity",
        "summary": "Electricity supply has been interrupted.",
        "urgency": "Critical",
        "suggested_department": "Electricity Department"
    }

    with pytest.raises(ValidationError):
        ComplaintAnalysis(**data)