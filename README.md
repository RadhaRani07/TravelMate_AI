
# TravelMate AI – Personalized Hotel Recommendation Engine

TravelMate AI is an AI-powered hotel recommendation system focused on helping travelers discover hotels in Thailand based on their preferences, budget, destination, and travel requirements.

## Project Overview

The goal is to build a personalized hotel recommendation platform using machine learning and modern web technologies.

## Current Features

- User registration and login
- Secure password hashing using Argon2
- JWT-based authentication
- User profile endpoint
- Role-based access control (User and Admin)
- Admin-only user management
- Activate and deactivate user accounts
- PostgreSQL database integration
- REST APIs using FastAPI
- Automated backend tests using Pytest

## Technology Stack

| Category | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Authentication | JWT, Argon2 |
| Validation | Pydantic |
| Testing | Pytest, HTTPX |
| Version Control | Git, GitHub |

## Project Structure

```text
TravelMate_AI/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   └── tests/
├── create_tables.py
├── test_db_connection.py
├── pytest.ini
├── .gitignore
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/RadhaRani07/TravelMate_AI.git
cd TravelMate_AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root and configure:

```env
DATABASE_URL=postgresql+psycopg://USERNAME:PASSWORD@localhost:5432/travelmate_db
JWT_SECRET_KEY=YOUR_NEW_SECRET_KEY
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Replace the placeholders with your own local configuration. Never upload `.env` or expose database passwords and JWT secrets.

### 6. Run the backend

```bash
python -m uvicorn backend.app.main:app --reload
```

### 7. Explore the API

Open the FastAPI Swagger documentation at `/docs` on your local server.

## Testing

Run the automated test suite:

```bash
python -m pytest
```

## Project Status

**Backend authentication and user management:** Implemented and tested.

**Hotel recommendation engine:** Under development.

**Frontend:** Planned.

**Machine Learning recommendation models:** Planned.

## Future Enhancements

- Hotel search and filtering
- Personalized hotel recommendations
- Content-based recommendation system
- Collaborative filtering
- Hybrid recommendation engine
- Recommendation evaluation metrics
- Next.js frontend
- Docker-based deployment
- CI/CD pipeline

## Disclaimer

This is an educational and portfolio project under development. Hotel prices, availability, and booking functionality will require a reliable external inventory provider before real-world use.

## Author

Radha Rani


GitHub: https://github.com/RadhaRani07
