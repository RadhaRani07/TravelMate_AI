
from fastapi import APIRouter, Depends, HTTPException, Query, Path
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import Hotel, User
from backend.app.schemas.hotel import HotelCreate, HotelResponse
from backend.app.core.security import require_admin


router = APIRouter(
    prefix="/api/v1/hotels",
    tags=["Hotels"]
)


# Create hotel (Admin only)
@router.post(
    "/",
    response_model=HotelResponse,
    status_code=201
)
def create_hotel(
    hotel_data: HotelCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    new_hotel = Hotel(**hotel_data.model_dump())

    db.add(new_hotel)
    db.commit()
    db.refresh(new_hotel)

    return new_hotel


# Get all active hotels (Public)
@router.get(
    "/",
    response_model=list[HotelResponse]
)
def get_all_hotels(
    db: Session = Depends(get_db)
):
    hotels = (
        db.query(Hotel)
        .filter(Hotel.is_active.is_(True))
        .order_by(Hotel.id.asc())
        .all()
    )

    return hotels


# Search hotels (Public)
@router.get(
    "/search",
    response_model=list[HotelResponse]
)
def search_hotels(
    city: str | None = Query(default=None, min_length=1, max_length=100),
    min_price: float | None = Query(default=None, gt=0),
    max_price: float | None = Query(default=None, gt=0),
    min_rating: float | None = Query(default=None, ge=0, le=10),
    db: Session = Depends(get_db)
):
    if (
        min_price is not None
        and max_price is not None
        and min_price > max_price
    ):
        raise HTTPException(
            status_code=400,
            detail="min_price cannot be greater than max_price"
        )

    query = db.query(Hotel).filter(
        Hotel.is_active.is_(True)
    )

    if city and city.strip():
        query = query.filter(
            Hotel.city.ilike(f"%{city.strip()}%")
        )

    if min_price is not None:
        query = query.filter(
            Hotel.price_per_night >= min_price
        )

    if max_price is not None:
        query = query.filter(
            Hotel.price_per_night <= max_price
        )

    if min_rating is not None:
        query = query.filter(
            Hotel.user_rating >= min_rating
        )

    return query.order_by(
        Hotel.price_per_night.asc(),
        Hotel.id.asc()
    ).all()


# Get hotel by ID (Public)
@router.get(
    "/{hotel_id}",
    response_model=HotelResponse
)
def get_hotel(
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

    return hotel
