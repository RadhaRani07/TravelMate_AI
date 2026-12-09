
from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app)


def create_authenticated_user(email):
    registration = client.post(
        "/api/v1/users/",
        json={
            "full_name": "Preference Test User",
            "email": email,
            "password": "SecurePass123"
        }
    )

    assert registration.status_code == 201

    login = client.post(
        "/api/v1/users/login",
        json={
            "email": email,
            "password": "SecurePass123"
        }
    )

    assert login.status_code == 200

    token = login.json()["access_token"]

    return {
        "Authorization": f"Bearer {token}"
    }


def test_get_user_preferences():
    headers = create_authenticated_user(
        "preference_get@travelmate.ai"
    )

    payload = {
        "preferred_city": "Bangkok",
        "preferred_country": "Thailand",
        "min_budget": 2000,
        "max_budget": 5000,
        "preferred_star_rating": 4,
        "preferred_amenities": [
            "Free Wi-Fi",
            "Swimming Pool"
        ],
        "preferred_currency": "THB"
    }

    create_response = client.post(
        "/api/v1/user-preferences/",
        json=payload,
        headers=headers
    )

    assert create_response.status_code == 201

    response = client.get(
        "/api/v1/user-preferences/me",
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["preferred_city"] == "Bangkok"
    assert response.json()["preferred_country"] == "Thailand"


def test_get_user_preferences_without_token():
    response = client.get(
        "/api/v1/user-preferences/me"
    )

    assert response.status_code == 401


def test_create_user_preference():
    headers = create_authenticated_user(
        "preference_create@travelmate.ai"
    )

    payload = {
        "preferred_city": "Phuket",
        "preferred_country": "Thailand",
        "min_budget": 2000,
        "max_budget": 6000,
        "preferred_star_rating": 4,
        "preferred_amenities": [
            "Free Wi-Fi",
            "Swimming Pool"
        ],
        "preferred_currency": "THB"
    }

    response = client.post(
        "/api/v1/user-preferences/",
        json=payload,
        headers=headers
    )

    assert response.status_code == 201
    assert response.json()["preferred_city"] == "Phuket"
    assert response.json()["user_id"] > 0


def test_create_duplicate_user_preference():
    headers = create_authenticated_user(
        "preference_duplicate@travelmate.ai"
    )

    payload = {
        "preferred_city": "Bangkok",
        "preferred_country": "Thailand",
        "min_budget": 2000,
        "max_budget": 6000,
        "preferred_star_rating": 4,
        "preferred_currency": "THB"
    }

    first_response = client.post(
        "/api/v1/user-preferences/",
        json=payload,
        headers=headers
    )

    second_response = client.post(
        "/api/v1/user-preferences/",
        json=payload,
        headers=headers
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409
    assert second_response.json()["detail"] == (
        "Preferences already exist for this user"
    )
