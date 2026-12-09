
from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime,
    Text,
    CheckConstraint
)
from sqlalchemy.sql import func

from backend.app.database import Base


class RecommendationFeedback(Base):
    __tablename__ = "recommendation_feedback"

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

    feedback_type = Column(String(30), nullable=False)

    rating = Column(Integer, nullable=True)

    comments = Column(Text, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "rating IS NULL OR (rating >= 1 AND rating <= 5)",
            name="check_feedback_rating"
        ),
    )
