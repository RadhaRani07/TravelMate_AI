
from pydantic import BaseModel, ConfigDict, Field


class AmenityCreate(BaseModel):
    hotel_id: int = Field(gt=0)
    amenity_name: str = Field(min_length=2, max_length=100)
    category: str | None = Field(default=None, max_length=50)


class AmenityResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    hotel_id: int
    amenity_name: str
    category: str | None
