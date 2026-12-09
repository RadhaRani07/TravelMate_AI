
from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field, model_validator


class BookingCreate(BaseModel):
    hotel_id: int | None = Field(default=None, gt=0)

    check_in: date
    check_out: date

    guests: int = Field(default=1, gt=0)

    total_price: float = Field(ge=0)

    currency: str = Field(
        default="THB",
        min_length=3,
        max_length=10
    )

    @model_validator(mode="after")
    def validate_dates(self):
        if self.check_out <= self.check_in:
            raise ValueError("check_out must be after check_in")

        return self


class BookingResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int | None
    hotel_id: int | None
    check_in: date
    check_out: date
    guests: int
    total_price: float
    currency: str
    booking_status: str
    created_at: datetime
