
from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app)


def create_user_and_login(
    email,
    full_name="Test User",
    password="SecurePass123"
):
    registration = client.post(
        "/api/v1/users/",
        json={
            "full_name": full_name,
            "email": email,
            "password": password
        }
    )

    assert registration.status_code == 201

    login = client.post(
        "/api/v1/users/login",
        json={
            "email": email,
            "password": password
        }
    )

    assert login.status_code == 200

    return login.json()["access_token"]


def create_admin_and_login(email="admin-test@travelmate.ai"):
    token = create_user_and_login(
        email=email,
        full_name="Admin Test User"
    )

    from backend.app.database import get_db
    from backend.app.models.users import User

    db_generator = app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        admin = db.query(User).filter(
            User.email == email
        ).first()

        admin.role = "admin"
        db.commit()

    finally:
        db_generator.close()

    login = client.post(
        "/api/v1/users/login",
        json={
            "email": email,
            "password": "SecurePass123"
        }
    )

    assert login.status_code == 200

    return login.json()["access_token"]


def test_register_user():
    payload = {
        "full_name": "New Test User",
        "email": "newuser@travelmate.ai",
        "password": "SecurePass123"
    }

    response = client.post(
        "/api/v1/users/",
        json=payload
    )

    assert response.status_code == 201
    assert response.json()["full_name"] == "New Test User"
    assert response.json()["email"] == "newuser@travelmate.ai"
    assert response.json()["is_active"] is True
    assert response.json()["role"] == "user"
    assert "hashed_password" not in response.json()
    assert "password" not in response.json()


def test_register_user_duplicate_email():
    payload = {
        "full_name": "Duplicate Test User",
        "email": "duplicate@travelmate.ai",
        "password": "SecurePass123"
    }

    first_response = client.post(
        "/api/v1/users/",
        json=payload
    )

    second_response = client.post(
        "/api/v1/users/",
        json=payload
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409
    assert second_response.json()["detail"] == "Email already registered"


def test_user_login_success():
    create_user_and_login(
        "login@travelmate.ai",
        "Login Test User"
    )

    response = client.post(
        "/api/v1/users/login",
        json={
            "email": "login@travelmate.ai",
            "password": "SecurePass123"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_user_login_wrong_password():
    client.post(
        "/api/v1/users/",
        json={
            "full_name": "Wrong Password User",
            "email": "wrongpass@travelmate.ai",
            "password": "SecurePass123"
        }
    )

    response = client.post(
        "/api/v1/users/login",
        json={
            "email": "wrongpass@travelmate.ai",
            "password": "WrongPassword123"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"


def test_user_login_nonexistent_email():
    response = client.post(
        "/api/v1/users/login",
        json={
            "email": "unknown@travelmate.ai",
            "password": "SecurePass123"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"


def test_user_login_inactive_user():
    registration = client.post(
        "/api/v1/users/",
        json={
            "full_name": "Inactive Test User",
            "email": "inactive@travelmate.ai",
            "password": "SecurePass123"
        }
    )

    assert registration.status_code == 201

    from backend.app.models.users import User
    from backend.app.database import get_db

    db_generator = app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        user = db.query(User).filter(
            User.email == "inactive@travelmate.ai"
        ).first()

        user.is_active = False
        db.commit()
    finally:
        db_generator.close()

    response = client.post(
        "/api/v1/users/login",
        json={
            "email": "inactive@travelmate.ai",
            "password": "SecurePass123"
        }
    )

    assert response.status_code == 403
    assert response.json()["detail"] == "User account is inactive"


def test_get_logged_in_user_valid_token():
    token = create_user_and_login(
        "protected@travelmate.ai",
        "Protected Test User"
    )

    response = client.get(
        "/api/v1/users/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["email"] == "protected@travelmate.ai"
    assert response.json()["full_name"] == "Protected Test User"
    assert response.json()["role"] == "user"
    assert "hashed_password" not in response.json()


def test_get_logged_in_user_without_token():
    response = client.get(
        "/api/v1/users/me"
    )

    assert response.status_code == 401


def test_get_logged_in_user_invalid_token():
    response = client.get(
        "/api/v1/users/me",
        headers={
            "Authorization": "Bearer invalid.jwt.token"
        }
    )

    assert response.status_code == 401


def test_admin_user_login_and_profile():
    token = create_admin_and_login()

    response = client.get(
        "/api/v1/users/me",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert response.json()["role"] == "admin"
    assert response.json()["email"] == "admin-test@travelmate.ai"


def test_admin_can_get_all_users():
    token = create_admin_and_login(
        "list-admin@travelmate.ai"
    )

    create_user_and_login(
        "listed-user@travelmate.ai",
        "Listed User"
    )

    response = client.get(
        "/api/v1/users/",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    emails = [
        user["email"] for user in response.json()
    ]

    assert "list-admin@travelmate.ai" in emails
    assert "listed-user@travelmate.ai" in emails

    for user in response.json():
        assert "hashed_password" not in user
        assert "password" not in user


def test_get_all_users_without_token():
    response = client.get(
        "/api/v1/users/"
    )

    assert response.status_code == 401


def test_regular_user_cannot_get_all_users():
    token = create_user_and_login(
        "regular-list@travelmate.ai"
    )

    response = client.get(
        "/api/v1/users/",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 403
    assert response.json()["detail"] == "Admin access required"


def test_admin_can_deactivate_user():
    token = create_admin_and_login(
        "deactivate-admin@travelmate.ai"
    )

    registration = client.post(
        "/api/v1/users/",
        json={
            "full_name": "Deactivate Target",
            "email": "deactivate-target@travelmate.ai",
            "password": "SecurePass123"
        }
    )

    assert registration.status_code == 201

    user_id = registration.json()["id"]

    response = client.patch(
        f"/api/v1/users/{user_id}/status",
        params={"is_active": False},
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert response.json()["is_active"] is False


def test_admin_can_activate_user():
    token = create_admin_and_login(
        "activate-admin@travelmate.ai"
    )

    registration = client.post(
        "/api/v1/users/",
        json={
            "full_name": "Activate Target",
            "email": "activate-target@travelmate.ai",
            "password": "SecurePass123"
        }
    )

    assert registration.status_code == 201

    user_id = registration.json()["id"]

    from backend.app.database import get_db
    from backend.app.models.users import User

    db_generator = app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        user = db.query(User).filter(
            User.id == user_id
        ).first()

        user.is_active = False
        db.commit()

    finally:
        db_generator.close()

    response = client.patch(
        f"/api/v1/users/{user_id}/status",
        params={"is_active": True},
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert response.json()["is_active"] is True


def test_admin_cannot_deactivate_own_account():
    token = create_admin_and_login(
        "self-deactivate@travelmate.ai"
    )

    from backend.app.database import get_db
    from backend.app.models.users import User

    db_generator = app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        admin = db.query(User).filter(
            User.email == "self-deactivate@travelmate.ai"
        ).first()

        admin_id = admin.id

    finally:
        db_generator.close()

    response = client.patch(
        f"/api/v1/users/{admin_id}/status",
        params={"is_active": False},
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Admin cannot deactivate their own account"


def test_admin_cannot_update_nonexistent_user():
    token = create_admin_and_login(
        "missing-user-admin@travelmate.ai"
    )

    response = client.patch(
        "/api/v1/users/999999/status",
        params={"is_active": False},
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


def test_regular_user_cannot_update_user_status():
    token = create_user_and_login(
        "regular-status@travelmate.ai"
    )

    response = client.patch(
        "/api/v1/users/1/status",
        params={"is_active": False},
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 403
    assert response.json()["detail"] == "Admin access required"


def test_update_user_status_without_token():
    response = client.patch(
        "/api/v1/users/1/status",
        params={"is_active": False}
    )

    assert response.status_code == 401
