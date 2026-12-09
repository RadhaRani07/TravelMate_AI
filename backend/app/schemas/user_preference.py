
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, model_validator


class UserPreferenceCreate(BaseModel):
    preferred_city: str | None = Field(
        default=None,
        max_length=100
    )

    preferred_country: str | None = Field(
        default="Thailand",
        max_length=100
    )

    min_budget: float | None = Field(
        default=None,
        gt=0
    )

    max_budget: float | None = Field(
        default=None,
        gt=0
    )

    preferred_star_rating: float | None = Field(
        default=None,
        ge=1,
        le=5
    )

    preferred_amenities: list[str] | None = None

    preferred_currency: str = Field(
        default="THB",
        min_length=3,
        max_length=10
    )

    @model_validator(mode="after")
    def validate_budget(self):
        if (
            self.min_budget is not None
            and self.max_budget is not None
            and self.min_budget > self.max_budget
        ):
            raise ValueError(
                "min_budget cannot be greater than max_budget"
            )

        return self


class UserPreferenceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    preferred_city: str | None
    preferred_country: str | None
    min_budget: float | None
    max_budget: float | None
    preferred_star_rating: float | None
    preferred_amenities: list[str] | None
    preferred_currency: str
    updated_at: datetime
