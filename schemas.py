
from pydantic import BaseModel, Field
from typing import Literal


class MaintenanceResult(BaseModel):

    complaint: str = Field(
        min_length=5,
        description="Original maintenance complaint"
    )

    issue_type: Literal[
        "Electrical",
        "Mechanical",
        "Sensor",
        "Unknown"
    ]

    priority: Literal[
        "Low",
        "Medium",
        "High"
    ]

    explanation: str = Field(
        min_length=5,
        description="Reason for issue classification and priority"
    )
