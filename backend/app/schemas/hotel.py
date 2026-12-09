
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class HotelCreate(BaseModel):
    name: str = Field(min_length=2, max_length=200)
    description: str | None = None

    city: str = Field(min_length=2, max_length=100)
    country: str = Field(min_length=2, max_length=100)
    address: str | None = None

    star_rating: float | None = Field(default=None, ge=1, le=5)
    user_rating: float | None = Field(default=None, ge=0, le=10)

    review_count: int = Field(default=0, ge=0)

    price_per_night: float | None = Field(default=None, gt=0)
    currency: str = Field(default="THB", min_length=3, max_length=10)


class HotelResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None
    city: str
    country: str
    address: str | None
    star_rating: float | None
    user_rating: float | None
    review_count: int
    price_per_night: float | None
    currency: str
    is_active: bool
    created_at: datetime
