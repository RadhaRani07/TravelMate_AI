
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import User, Hotel, Recommendation
from backend.app.schemas.recommendation import (
    RecommendationCreate,
    RecommendationResponse
)
from backend.app.core.security import get_current_user


router = APIRouter(
    prefix="/api/v1/recommendations",
    tags=["Recommendations"]
)


@router.post(
    "/",
    response_model=RecommendationResponse,
    status_code=201
)
def create_recommendation(
    recommendation_data: RecommendationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if recommendation_data.hotel_id is not None:
        hotel = db.query(Hotel).filter(
            Hotel.id == recommendation_data.hotel_id,
            Hotel.is_active.is_(True)
        ).first()

        if hotel is None:
            raise HTTPException(
                status_code=404,
                detail="Active hotel not found"
            )

    new_recommendation = Recommendation(
        user_id=current_user.id,
        hotel_id=recommendation_data.hotel_id,
        recommendation_score=recommendation_data.recommendation_score,
        ranking_position=recommendation_data.ranking_position,
        model_version=recommendation_data.model_version,
        explanation=recommendation_data.explanation
    )

    db.add(new_recommendation)
    db.commit()
    db.refresh(new_recommendation)

    return new_recommendation


@router.get(
    "/me",
    response_model=list[RecommendationResponse]
)
def get_my_recommendations(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return (
        db.query(Recommendation)
        .filter(Recommendation.user_id == current_user.id)
        .order_by(
            Recommendation.ranking_position.asc().nullslast(),
            Recommendation.id.asc()
        )
        .all()
    )
