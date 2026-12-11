
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.api.hotels import router as hotels_router
from backend.app.api.amenities import router as amenities_router
from backend.app.api.hotel_prices import router as hotel_prices_router
from backend.app.api.user_preferences import router as user_preferences_router
from backend.app.api.user_events import router as user_events_router
from backend.app.api.bookings import router as bookings_router
from backend.app.api.recommendation_feedback import router as recommendation_feedback_router
from backend.app.api.recommendations import router as recommendations_router
from backend.app.api.users import router as users_router


app = FastAPI(
    title="TravelMate AI",
    description="Personalized Hotel Recommendation Engine",
    version="1.0.0"
)


# CORS configuration
allowed_origins = [
    "http://localhost:3000",
    "https://travel-mate-ai-lake.vercel.app",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "project": "TravelMate AI",
        "message": "Welcome to TravelMate AI API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "TravelMate AI Backend"
    }


app.include_router(hotels_router)
app.include_router(amenities_router)
app.include_router(hotel_prices_router)
app.include_router(user_preferences_router)
app.include_router(user_events_router)
app.include_router(bookings_router)
app.include_router(recommendation_feedback_router)
app.include_router(recommendations_router)
app.include_router(users_router)
