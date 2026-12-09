
from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import Hotel, HotelPrice, User
from backend.app.schemas.hotel_price import (
    HotelPriceCreate,
    HotelPriceResponse
)
from backend.app.core.security import require_admin


router = APIRouter(
    prefix="/api/v1/hotel-prices",
    tags=["Hotel Prices"]
)


# Create hotel price (Admin only)
@router.post(
    "/",
    response_model=HotelPriceResponse,
    status_code=201
)
def create_hotel_price(
    price_data: HotelPriceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    hotel = db.query(Hotel).filter(
        Hotel.id == price_data.hotel_id,
        Hotel.is_active.is_(True)
    ).first()

    if hotel is None:
        raise HTTPException(
            status_code=404,
            detail="Active hotel not found"
        )

    new_price = HotelPrice(
        **price_data.model_dump()
    )

    db.add(new_price)
    db.commit()
    db.refresh(new_price)

    return new_price


# Get hotel prices (Public)
@router.get(
    "/hotel/{hotel_id}",
    response_model=list[HotelPriceResponse]
)
def get_hotel_prices(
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
        db.query(HotelPrice)
        .filter(HotelPrice.hotel_id == hotel_id)
        .order_by(
            HotelPrice.recorded_at.desc(),
            HotelPrice.id.desc()
        )
        .all()
    )
