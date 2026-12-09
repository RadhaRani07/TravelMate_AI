
from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app)


def create_authenticated_user(email):
    register_payload = {
        "full_name": "TravelMate Booking Tester",
        "email": email,
        "password": "TestPassword123"
    }

    register_response = client.post(
        "/api/v1/users/",
        json=register_payload
    )

    assert register_response.status_code == 201

    user_id = register_response.json()["id"]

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
        "headers": {
            "Authorization": f"Bearer {token}"
        },
        "user_id": user_id
    }


def test_get_user_bookings():
    auth = create_authenticated_user(
        "bookings_get@travelmate.ai"
    )

    response = client.get(
        "/api/v1/bookings/me",
        headers=auth["headers"]
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    for booking in response.json():
        assert booking["user_id"] == auth["user_id"]


def test_get_user_bookings_without_token():
    response = client.get(
        "/api/v1/bookings/me"
    )

    assert response.status_code == 401


def test_create_booking():
    auth = create_authenticated_user(
        "bookings_create@travelmate.ai"
    )

    payload = {
        "hotel_id": 4,
        "check_in": "2027-02-10",
        "check_out": "2027-02-13",
        "guests": 2,
        "total_price": 12000,
        "currency": "THB"
    }

    response = client.post(
        "/api/v1/bookings/",
        json=payload,
        headers=auth["headers"]
    )

    assert response.status_code == 201
    assert response.json()["user_id"] == auth["user_id"]
    assert response.json()["hotel_id"] == 4
    assert response.json()["check_in"] == "2027-02-10"
    assert response.json()["check_out"] == "2027-02-13"
    assert response.json()["guests"] == 2
    assert response.json()["total_price"] == 12000
    assert response.json()["currency"] == "THB"
