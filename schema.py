from typing import Literal

from pydantic import BaseModel, Field


class TriageRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        max_length=2000
    )


class TriageResponse(BaseModel):
    category: Literal[
        "bug",
        "billing",
        "account",
        "feature_request",
        "other"
    ]

    urgency: Literal[
        "low",
        "normal",
        "high",
        "critical"
    ]

    confidence: float = Field(
        ...,
        ge=0.0,
        le=1.0
    )

    reason: str = Field(
        ...,
        min_length=1
    )