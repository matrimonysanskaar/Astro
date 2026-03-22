from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from routes import match, numerology, partner_recommendation, combined
from services.numerology_service import init_db

# Initialize database on startup
init_db()

app = FastAPI(
    title="Astrology Match & Numerology API - Combined Version",
    description="Static HTML frontend with combined API endpoint",
    version="2.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(match.router)
app.include_router(numerology.router)
app.include_router(partner_recommendation.router)
app.include_router(combined.router)

# Static files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def serve_frontend():
    return FileResponse("static/index.html")

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

