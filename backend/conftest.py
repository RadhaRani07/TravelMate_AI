
import pytest
from sqlalchemy import create_engine, text
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import NullPool

from backend.app.database import Base, settings, get_db
from backend.app.models import (
    User,
    Hotel,
    UserPreference
)
from backend.app.main import app
from fastapi.testclient import TestClient


@pytest.fixture(scope="session")
def test_engine():
    # Use the existing database credentials,
    # but connect only to the dedicated test database.
    test_url = settings.DATABASE_URL

    from sqlalchemy.engine import make_url

    test_url = make_url(test_url).set(
        database="travelmate_test_db"
    )

    if test_url.database != "travelmate_test_db":
        raise RuntimeError(
            "Unsafe database configuration"
        )

    engine = create_engine(
        test_url,
        pool_pre_ping=True,
        poolclass=NullPool
    )

    # Reset only the dedicated test database.
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    TestSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine
    )

    # Create isolated sample records.
    with TestSessionLocal() as db:
        user = User(
            full_name="TravelMate Test User",
            email="test@travelmate.ai",
            hashed_password="test_password_hash",
            is_active=True
        )

        hotel = Hotel(
            id=4,
            name="TravelMate Thailand Demo Hotel",
            description="Test hotel for Bangkok",
            city="Bangkok",
            country="Thailand",
            address="Bangkok, Thailand",
            star_rating=4,
            user_rating=8.5,
            review_count=100,
            price_per_night=3500,
            currency="THB",
            is_active=True
        )

        db.add_all([user, hotel])
        db.flush()

        preference = UserPreference(
            id=1,
            user_id=1,
            preferred_city="Bangkok",
            preferred_country="Thailand",
            min_budget=2000,
            max_budget=5000,
            preferred_star_rating=4,
            preferred_amenities=[
                "Free Wi-Fi",
                "Swimming Pool"
            ],
            preferred_currency="THB"
        )

        db.add(preference)
        db.commit()
        
        db.execute(
            text(
                "SELECT setval("
                "pg_get_serial_sequence('user_preferences', 'id'), "
                "COALESCE((SELECT MAX(id) FROM user_preferences), 1)"
                ")"
            )
        )
        db.commit()

    yield engine

    # Clean up only the test database.
    Base.metadata.drop_all(bind=engine)
    engine.dispose()



@pytest.fixture(autouse=True)
def override_database_dependency(test_engine):
    connection = test_engine.connect()
    transaction = connection.begin()

    TestSessionLocal = sessionmaker(
        bind=connection,
        autocommit=False,
        autoflush=False,
        join_transaction_mode="create_savepoint"
    )

    def override_get_db():
        db = TestSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    try:
        yield
    finally:
        app.dependency_overrides.clear()
        transaction.rollback()
        connection.close()
