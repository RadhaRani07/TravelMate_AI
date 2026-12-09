
from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, StringConstraints


class RecommendationFeedbackCreate(BaseModel):
    hotel_id: int | None = Field(default=None, gt=0)

    feedback_type: Annotated[
        str,
        StringConstraints(
            min_length=2,
            max_length=30,
            strip_whitespace=True
        )
    ]

    rating: int | None = Field(
        default=None,
        ge=1,
        le=5
    )

    comments: str | None = None


class RecommendationFeedbackResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int | None
    hotel_id: int | None
    feedback_type: str
    rating: int | None
    comments: str | None
    created_at: datetime
