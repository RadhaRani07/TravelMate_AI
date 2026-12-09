
from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    ForeignKey,
    Date,
    DateTime,
    CheckConstraint
)
from sqlalchemy.sql import func

from backend.app.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True
    )

    hotel_id = Column(
        Integer,
        ForeignKey("hotels.id", ondelete="SET NULL"),
        nullable=True
    )

    check_in = Column(Date, nullable=False)

    check_out = Column(Date, nullable=False)

    guests = Column(Integer, nullable=False, default=1)

    total_price = Column(Float, nullable=False)

    currency = Column(String(10), default="USD", nullable=False)

    booking_status = Column(
        String(30),
        default="pending",
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "check_out > check_in",
            name="check_valid_booking_dates"
        ),
        CheckConstraint(
            "guests > 0",
            name="check_positive_guests"
        ),
        CheckConstraint(
            "total_price >= 0",
            name="check_non_negative_total_price"
        ),
    )
