
from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class UserEventCreate(BaseModel):
    hotel_id: int | None = Field(default=None, gt=0)

    event_type: str = Field(min_length=2, max_length=50)

    event_data: dict[str, Any] | None = None


class UserEventResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int | None
    hotel_id: int | None
    event_type: str
    event_data: dict[str, Any] | None
    created_at: datetime
