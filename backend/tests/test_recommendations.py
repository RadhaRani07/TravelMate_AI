
from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app)


def create_authenticated_user(email):
    register_payload = {
        "full_name": "TravelMate Recommendation Tester",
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


def test_get_user_recommendations():
    auth = create_authenticated_user(
        "recommendations_get@travelmate.ai"
    )

    response = client.get(
        "/api/v1/recommendations/me",
        headers=auth["headers"]
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    for recommendation in response.json():
        assert recommendation["user_id"] == auth["user_id"]


def test_get_user_recommendations_without_token():
    response = client.get(
        "/api/v1/recommendations/me"
    )

    assert response.status_code == 401


def test_create_recommendation():
    auth = create_authenticated_user(
        "recommendations_create@travelmate.ai"
    )

    payload = {
        "hotel_id": 4,
        "recommendation_score": 0.95,
        "ranking_position": 1,
        "model_version": "pytest-v1",
        "explanation": {
            "reason": "Matches preferred city and budget",
            "city_match": True,
            "budget_match": True
        }
    }

    response = client.post(
        "/api/v1/recommendations/",
        json=payload,
        headers=auth["headers"]
    )

    assert response.status_code == 201
    assert response.json()["user_id"] == auth["user_id"]
    assert response.json()["hotel_id"] == 4
    assert response.json()["recommendation_score"] == 0.95
    assert response.json()["ranking_position"] == 1
    assert response.json()["model_version"] == "pytest-v1"
    assert response.json()["explanation"]["city_match"] is True


def test_create_recommendation_without_token():
    payload = {
        "hotel_id": 4,
        "recommendation_score": 0.95,
        "ranking_position": 1,
        "model_version": "pytest-v1"
    }

    response = client.post(
        "/api/v1/recommendations/",
        json=payload
    )

    assert response.status_code == 401
