
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import User, Hotel, RecommendationFeedback
from backend.app.schemas.recommendation_feedback import (
    RecommendationFeedbackCreate,
    RecommendationFeedbackResponse
)
from backend.app.core.security import get_current_user


router = APIRouter(
    prefix="/api/v1/recommendation-feedback",
    tags=["Recommendation Feedback"]
)


@router.post(
    "/",
    response_model=RecommendationFeedbackResponse,
    status_code=201
)
def create_feedback(
    feedback_data: RecommendationFeedbackCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if feedback_data.hotel_id is not None:
        hotel = db.query(Hotel).filter(
            Hotel.id == feedback_data.hotel_id,
            Hotel.is_active.is_(True)
        ).first()

        if hotel is None:
            raise HTTPException(
                status_code=404,
                detail="Active hotel not found"
            )

    new_feedback = RecommendationFeedback(
        user_id=current_user.id,
        hotel_id=feedback_data.hotel_id,
        feedback_type=feedback_data.feedback_type,
        rating=feedback_data.rating,
        comments=feedback_data.comments
    )

    db.add(new_feedback)
    db.commit()
    db.refresh(new_feedback)

    return new_feedback


@router.get(
    "/me",
    response_model=list[RecommendationFeedbackResponse]
)
def get_my_feedback(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return (
        db.query(RecommendationFeedback)
        .filter(
            RecommendationFeedback.user_id == current_user.id
        )
        .order_by(
            RecommendationFeedback.created_at.desc(),
            RecommendationFeedback.id.desc()
        )
        .all()
    )
