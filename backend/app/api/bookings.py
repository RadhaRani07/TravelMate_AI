
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import User, Hotel, Booking
from backend.app.schemas.booking import (
    BookingCreate,
    BookingResponse
)
from backend.app.core.security import get_current_user


router = APIRouter(
    prefix="/api/v1/bookings",
    tags=["Bookings"]
)


@router.post(
    "/",
    response_model=BookingResponse,
    status_code=201
)
def create_booking(
    booking_data: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if booking_data.hotel_id is not None:
        hotel = db.query(Hotel).filter(
            Hotel.id == booking_data.hotel_id,
            Hotel.is_active.is_(True)
        ).first()

        if hotel is None:
            raise HTTPException(
                status_code=404,
                detail="Active hotel not found"
            )

    new_booking = Booking(
        user_id=current_user.id,
        hotel_id=booking_data.hotel_id,
        check_in=booking_data.check_in,
        check_out=booking_data.check_out,
        guests=booking_data.guests,
        total_price=booking_data.total_price,
        currency=booking_data.currency
    )

    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)

    return new_booking


@router.get(
    "/me",
    response_model=list[BookingResponse]
)
def get_my_bookings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return (
        db.query(Booking)
        .filter(Booking.user_id == current_user.id)
        .order_by(
            Booking.created_at.desc(),
            Booking.id.desc()
        )
        .all()
    )
