
from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    Float,
    JSON,
    DateTime
)
from sqlalchemy.sql import func

from backend.app.database import Base


class UserPreference(Base):
    __tablename__ = "user_preferences"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        unique=True,
        nullable=False
    )

    preferred_city = Column(String(100), nullable=True)

    preferred_country = Column(String(100), nullable=True)

    min_budget = Column(Float, nullable=True)

    max_budget = Column(Float, nullable=True)

    preferred_star_rating = Column(Float, nullable=True)

    preferred_amenities = Column(JSON, nullable=True)

    preferred_currency = Column(
        String(10),
        default="USD",
        nullable=False
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
