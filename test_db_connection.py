
from sqlalchemy import text
from backend.app.database import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))
        print("PostgreSQL Connection Successful!")
        print(result.fetchone()[0])

except Exception as e:
    print("Database Connection Failed!")
    print(e)
