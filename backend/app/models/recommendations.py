
from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    ForeignKey,
    DateTime,
    JSON
)
from sqlalchemy.sql import func

from backend.app.database import Base


class Recommendation(Base):
    __tablename__ = "recommendations"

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

    recommendation_score = Column(Float, nullable=True)

    ranking_position = Column(Integer, nullable=True)

    model_version = Column(String(100), nullable=True)

    explanation = Column(JSON, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
