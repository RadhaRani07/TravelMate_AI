
from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint

from backend.app.database import Base


class HotelAmenity(Base):
    __tablename__ = "hotel_amenities"

    id = Column(Integer, primary_key=True, index=True)

    hotel_id = Column(
        Integer,
        ForeignKey("hotels.id", ondelete="CASCADE"),
        nullable=False
    )

    amenity_name = Column(String(100), nullable=False)

    category = Column(String(50), nullable=True)

    __table_args__ = (
        UniqueConstraint(
            "hotel_id",
            "amenity_name",
            name="uq_hotel_amenity"
        ),
    )
