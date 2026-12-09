
from fastapi.testclient import TestClient

from backend.app.main import app
from backend.app.database import get_db
from backend.app.models import User


client = TestClient(app)


def create_authenticated_user(email, make_admin=False):
    register_payload = {
        "full_name": "TravelMate Hotel Tester",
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


def test_get_all_hotels():
    response = client.get("/api/v1/hotels/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_hotel_by_id():
    response = client.get("/api/v1/hotels/4")

    assert response.status_code == 200
    assert response.json()["id"] == 4
    assert response.json()["name"] == "TravelMate Thailand Demo Hotel"


def test_get_hotel_invalid_id():
    response = client.get("/api/v1/hotels/0")

    assert response.status_code == 422


def test_search_hotels_by_city():
    response = client.get(
        "/api/v1/hotels/search",
        params={"city": "Bangkok"}
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_search_hotels_by_price_range():
    response = client.get(
        "/api/v1/hotels/search",
        params={
            "min_price": 2000,
            "max_price": 5000
        }
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    for hotel in response.json():
        assert 2000 <= hotel["price_per_night"] <= 5000


def test_search_hotels_invalid_price_range():
    response = client.get(
        "/api/v1/hotels/search",
        params={
            "min_price": 5000,
            "max_price": 2000
        }
    )

    assert response.status_code == 400


def test_create_hotel_as_admin():
    headers = create_authenticated_user(
        "hotel_admin@travelmate.ai",
        make_admin=True
    )

    payload = {
        "name": "Pytest Created Hotel",
        "description": "Hotel created during automated testing",
        "city": "Phuket",
        "country": "Thailand",
        "address": "Phuket, Thailand",
        "star_rating": 4,
        "user_rating": 8.0,
        "review_count": 50,
        "price_per_night": 4000,
        "currency": "THB"
    }

    response = client.post(
        "/api/v1/hotels/",
        json=payload,
        headers=headers
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Pytest Created Hotel"
    assert response.json()["city"] == "Phuket"


def test_create_hotel_as_normal_user_forbidden():
    headers = create_authenticated_user(
        "hotel_user@travelmate.ai"
    )

    payload = {
        "name": "Unauthorized User Hotel",
        "description": "Normal users cannot create hotels",
        "city": "Pattaya",
        "country": "Thailand",
        "address": "Pattaya, Thailand",
        "star_rating": 3,
        "user_rating": 7.5,
        "review_count": 20,
        "price_per_night": 2500,
        "currency": "THB"
    }

    response = client.post(
        "/api/v1/hotels/",
        json=payload,
        headers=headers
    )

    assert response.status_code == 403
    assert response.json()["detail"] == "Admin access required"


def test_create_hotel_without_token():
    payload = {
        "name": "Unauthorized Test Hotel",
        "description": "This hotel should not be created",
        "city": "Pattaya",
        "country": "Thailand",
        "address": "Pattaya, Thailand",
        "star_rating": 3,
        "user_rating": 7.5,
        "review_count": 20,
        "price_per_night": 2500,
        "currency": "THB"
    }

    response = client.post(
        "/api/v1/hotels/",
        json=payload
    )

    assert response.status_code == 401
