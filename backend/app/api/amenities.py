
from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import Hotel, HotelAmenity, User
from backend.app.schemas.amenity import (
    AmenityCreate,
    AmenityResponse
)
from backend.app.core.security import require_admin


router = APIRouter(
    prefix="/api/v1/amenities",
    tags=["Amenities"]
)


# Create amenity (Admin only)
@router.post(
    "/",
    response_model=AmenityResponse,
    status_code=201
)
def create_amenity(
    amenity_data: AmenityCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    amenity_name = amenity_data.amenity_name.strip()

    hotel = db.query(Hotel).filter(
        Hotel.id == amenity_data.hotel_id,
        Hotel.is_active.is_(True)
    ).first()

    if hotel is None:
        raise HTTPException(
            status_code=404,
            detail="Active hotel not found"
        )

    existing_amenity = db.query(HotelAmenity).filter(
        HotelAmenity.hotel_id == amenity_data.hotel_id,
        HotelAmenity.amenity_name.ilike(amenity_name)
    ).first()

    if existing_amenity:
        raise HTTPException(
            status_code=409,
            detail="This amenity already exists for this hotel"
        )

    new_amenity = HotelAmenity(
        hotel_id=amenity_data.hotel_id,
        amenity_name=amenity_name,
        category=amenity_data.category.strip()
        if amenity_data.category
        else None
    )

    db.add(new_amenity)
    db.commit()
    db.refresh(new_amenity)

    return new_amenity


# Get hotel amenities (Public)
@router.get(
    "/hotel/{hotel_id}",
    response_model=list[AmenityResponse]
)
def get_hotel_amenities(
    hotel_id: int = Path(gt=0),
    db: Session = Depends(get_db)
):
    hotel = db.query(Hotel).filter(
        Hotel.id == hotel_id,
        Hotel.is_active.is_(True)
    ).first()

    if hotel is None:
        raise HTTPException(
            status_code=404,
            detail="Active hotel not found"
        )

    return (
        db.query(HotelAmenity)
        .filter(HotelAmenity.hotel_id == hotel_id)
        .order_by(HotelAmenity.id.asc())
        .all()
    )
