
from sqlalchemy import Column, Integer, String, Text, Float, Boolean, DateTime
from sqlalchemy.sql import func

from backend.app.database import Base


class Hotel(Base):
    __tablename__ = "hotels"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(200), nullable=False)

    description = Column(Text, nullable=True)

    city = Column(String(100), nullable=False)

    country = Column(String(100), nullable=False)

    address = Column(Text, nullable=True)

    star_rating = Column(Float, nullable=True)

    user_rating = Column(Float, nullable=True)

    review_count = Column(Integer, default=0, nullable=False)

    price_per_night = Column(Float, nullable=True)

    currency = Column(String(10), default="USD", nullable=False)

    is_active = Column(Boolean, default=True, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
