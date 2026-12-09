from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class HotelPriceCreate(BaseModel):
    hotel_id: int = Field(gt=0)

    price_per_night: float = Field(gt=0)

    currency: str = Field(default="THB", min_length=3, max_length=10)

    source: str | None = Field(default=None, max_length=100)


class HotelPriceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    hotel_id: int
    price_per_night: float
    currency: str
    source: str | None
    recorded_at: datetime