
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import UserEvent, Hotel, User
from backend.app.schemas.user_event import (
    UserEventCreate,
    UserEventResponse
)
from backend.app.core.security import get_current_user


router = APIRouter(
    prefix="/api/v1/user-events",
    tags=["User Events"]
)


@router.post(
    "/",
    response_model=UserEventResponse,
    status_code=201
)
def create_user_event(
    event_data: UserEventCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if event_data.hotel_id is not None:
        hotel = db.query(Hotel).filter(
            Hotel.id == event_data.hotel_id,
            Hotel.is_active.is_(True)
        ).first()

        if hotel is None:
            raise HTTPException(
                status_code=404,
                detail="Active hotel not found"
            )

    new_event = UserEvent(
        user_id=current_user.id,
        hotel_id=event_data.hotel_id,
        event_type=event_data.event_type,
        event_data=event_data.event_data
    )

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return new_event


@router.get(
    "/me",
    response_model=list[UserEventResponse]
)
def get_my_events(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return (
        db.query(UserEvent)
        .filter(UserEvent.user_id == current_user.id)
        .order_by(
            UserEvent.created_at.desc(),
            UserEvent.id.desc()
        )
        .all()
    )
