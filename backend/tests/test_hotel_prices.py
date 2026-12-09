
from fastapi.testclient import TestClient

from backend.app.main import app
from backend.app.database import get_db
from backend.app.models import User


client = TestClient(app)


def create_authenticated_user(email, make_admin=False):
    register_payload = {
        "full_name": "TravelMate Price Tester",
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


def test_get_hotel_prices():
    response = client.get("/api/v1/hotel-prices/hotel/4")

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    for price in response.json():
        assert price["hotel_id"] == 4


def test_get_hotel_prices_invalid_id():
    response = client.get("/api/v1/hotel-prices/hotel/0")

    assert response.status_code == 422


def test_create_hotel_price_as_admin():
    headers = create_authenticated_user(
        "hotel_price_admin@travelmate.ai",
        make_admin=True
    )

    payload = {
        "hotel_id": 4,
        "price_per_night": 4200,
        "currency": "THB",
        "source": "Pytest Test Data"
    }

    response = client.post(
        "/api/v1/hotel-prices/",
        json=payload,
        headers=headers
    )

    assert response.status_code == 201
    assert response.json()["hotel_id"] == 4
    assert response.json()["price_per_night"] == 4200
    assert response.json()["currency"] == "THB"


def test_create_hotel_price_as_normal_user_forbidden():
    headers = create_authenticated_user(
        "hotel_price_user@travelmate.ai"
    )

    payload = {
        "hotel_id": 4,
        "price_per_night": 4200,
        "currency": "THB",
        "source": "Unauthorized Test Data"
    }

    response = client.post(
        "/api/v1/hotel-prices/",
        json=payload,
        headers=headers
    )

    assert response.status_code == 403
    assert response.json()["detail"] == "Admin access required"


def test_create_hotel_price_without_token():
    payload = {
        "hotel_id": 4,
        "price_per_night": 4200,
        "currency": "THB",
        "source": "Unauthorized Test Data"
    }

    response = client.post(
        "/api/v1/hotel-prices/",
        json=payload
    )

    assert response.status_code == 401
