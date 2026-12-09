
from fastapi.testclient import TestClient

from backend.app.main import app
from backend.app.database import get_db
from backend.app.models import User


client = TestClient(app)


def create_authenticated_user(email, make_admin=False):
    register_payload = {
        "full_name": "TravelMate Amenity Tester",
        "email": email,
        "password": "TestPassword123"
    }

    register_response = client.post(
        "/api/v1/users/",
        json=register_payload
    )

    assert register_response.status_code == 201

    # Promote user only inside the isolated test database.
    if make_admin:
        db_generator = app.dependency_overrides[get_db]()
        db = next(db_generator)

        try:
            user = db.query(User).filter(
                User.email == email
            ).first()

            assert user is not None

            user.role = "admin"
            db.commit()

        finally:
            db_generator.close()

    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": email,
            "password": "TestPassword123"
        }
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]

    return {
        "Authorization": f"Bearer {token}"
    }


def test_get_hotel_amenities():
    response = client.get("/api/v1/amenities/hotel/4")

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    for amenity in response.json():
        assert amenity["hotel_id"] == 4


def test_get_amenities_invalid_hotel_id():
    response = client.get("/api/v1/amenities/hotel/0")

    assert response.status_code == 422


def test_create_amenity_as_admin():
    headers = create_authenticated_user(
        "amenity_admin@travelmate.ai",
        make_admin=True
    )

    payload = {
        "hotel_id": 4,
        "amenity_name": "Gym",
        "category": "Fitness"
    }

    response = client.post(
        "/api/v1/amenities/",
        json=payload,
        headers=headers
    )

    assert response.status_code == 201
    assert response.json()["hotel_id"] == 4
    assert response.json()["amenity_name"] == "Gym"
    assert response.json()["category"] == "Fitness"


def test_create_amenity_as_normal_user_forbidden():
    headers = create_authenticated_user(
        "amenity_user@travelmate.ai"
    )

    payload = {
        "hotel_id": 4,
        "amenity_name": "Unauthorized Gym",
        "category": "Fitness"
    }

    response = client.post(
        "/api/v1/amenities/",
        json=payload,
        headers=headers
    )

    assert response.status_code == 403
    assert response.json()["detail"] == "Admin access required"


def test_create_amenity_without_token():
    payload = {
        "hotel_id": 4,
        "amenity_name": "Unauthorized Gym",
        "category": "Fitness"
    }

    response = client.post(
        "/api/v1/amenities/",
        json=payload
    )

    assert response.status_code == 401
