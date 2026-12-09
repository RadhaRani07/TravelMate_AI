
from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app)


def create_authenticated_user(email):
    register_payload = {
        "full_name": "TravelMate Event Tester",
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


def test_get_user_events():
    auth = create_authenticated_user(
        "events_get@travelmate.ai"
    )

    headers = auth["headers"]
    user_id = auth["user_id"]

    response = client.get(
        "/api/v1/user-events/me",
        headers=headers
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    for event in response.json():
        assert event["user_id"] == user_id


def test_get_user_events_without_token():
    response = client.get(
        "/api/v1/user-events/me"
    )

    assert response.status_code == 401


def test_create_user_event():
    auth = create_authenticated_user(
        "events_create@travelmate.ai"
    )

    headers = auth["headers"]
    user_id = auth["user_id"]

    payload = {
        "hotel_id": 4,
        "event_type": "hotel_view",
        "event_data": {
            "source": "pytest",
            "city": "Bangkok"
        }
    }

    response = client.post(
        "/api/v1/user-events/",
        json=payload,
        headers=headers
    )

    assert response.status_code == 201
    assert response.json()["user_id"] == user_id
    assert response.json()["hotel_id"] == 4
    assert response.json()["event_type"] == "hotel_view"
    assert response.json()["event_data"]["source"] == "pytest"
