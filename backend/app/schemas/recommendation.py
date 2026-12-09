
from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class RecommendationCreate(BaseModel):
    hotel_id: int | None = Field(default=None, gt=0)

    recommendation_score: float | None = Field(
        default=None,
        ge=0,
        le=1
    )

    ranking_position: int | None = Field(
        default=None,
        gt=0
    )

    model_version: str | None = Field(
        default=None,
        max_length=100
    )

    explanation: dict[str, Any] | None = None


class RecommendationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int | None
    hotel_id: int | None
    recommendation_score: float | None
    ranking_position: int | None
    model_version: str | None
    explanation: dict[str, Any] | None
    created_at: datetime
