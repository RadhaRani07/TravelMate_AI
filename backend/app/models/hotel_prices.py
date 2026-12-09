
from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    ForeignKey,
    DateTime,
    CheckConstraint
)
from sqlalchemy.sql import func

from backend.app.database import Base


class HotelPrice(Base):
    __tablename__ = "hotel_prices"

    id = Column(Integer, primary_key=True, index=True)

    hotel_id = Column(
        Integer,
        ForeignKey("hotels.id", ondelete="CASCADE"),
        nullable=False
    )

    price_per_night = Column(Float, nullable=False)

    currency = Column(String(10), default="USD", nullable=False)

    source = Column(String(100), nullable=True)

    recorded_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "price_per_night > 0",
            name="check_positive_hotel_price"
        ),
    )
