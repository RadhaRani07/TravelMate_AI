
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import UserPreference
from backend.app.schemas.user_preference import (
    UserPreferenceCreate,
    UserPreferenceResponse
)
from backend.app.core.security import get_current_user
from backend.app.models.users import User


router = APIRouter(
    prefix="/api/v1/user-preferences",
    tags=["User Preferences"]
)


@router.post(
    "/",
    response_model=UserPreferenceResponse,
    status_code=201
)
def create_user_preference(
    preference_data: UserPreferenceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    existing_preference = db.query(UserPreference).filter(
        UserPreference.user_id == current_user.id
    ).first()

    if existing_preference:
        raise HTTPException(
            status_code=409,
            detail="Preferences already exist for this user"
        )

    new_preference = UserPreference(
        user_id=current_user.id,
        **preference_data.model_dump()
    )

    db.add(new_preference)
    db.commit()
    db.refresh(new_preference)

    return new_preference


@router.get(
    "/me",
    response_model=UserPreferenceResponse
)
def get_my_preference(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    preference = db.query(UserPreference).filter(
        UserPreference.user_id == current_user.id
    ).first()

    if preference is None:
        raise HTTPException(
            status_code=404,
            detail="User preferences not found"
        )

    return preference
