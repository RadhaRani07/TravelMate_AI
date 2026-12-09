
from backend.app.database import Base, engine
from backend.app.models import User, Hotel

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")

print("Available tables:")
for table_name in Base.metadata.tables:
    print("-", table_name)
