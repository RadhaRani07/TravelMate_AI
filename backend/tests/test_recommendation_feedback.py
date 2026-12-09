
from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app)


def create_authenticated_user(email):
    register_payload = {
        "full_name": "TravelMate Feedback Tester",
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


def test_get_user_feedback():
    auth = create_authenticated_user(
        "feedback_get@travelmate.ai"
    )

    response = client.get(
        "/api/v1/recommendation-feedback/me",
        headers=auth["headers"]
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    for feedback in response.json():
        assert feedback["user_id"] == auth["user_id"]


def test_get_user_feedback_without_token():
    response = client.get(
        "/api/v1/recommendation-feedback/me"
    )

    assert response.status_code == 401


def test_create_recommendation_feedback():
    auth = create_authenticated_user(
        "feedback_create@travelmate.ai"
    )

    payload = {
        "hotel_id": 4,
        "feedback_type": "like",
        "rating": 5,
        "comments": "Great hotel recommendation from pytest"
    }

    response = client.post(
        "/api/v1/recommendation-feedback/",
        json=payload,
        headers=auth["headers"]
    )

    assert response.status_code == 201
    assert response.json()["user_id"] == auth["user_id"]
    assert response.json()["hotel_id"] == 4
    assert response.json()["feedback_type"] == "like"
    assert response.json()["rating"] == 5
    assert response.json()["comments"] == "Great hotel recommendation from pytest"
