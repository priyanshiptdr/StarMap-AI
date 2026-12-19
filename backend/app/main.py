from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.core.config import UPLOADS_DIR, REPORTS_DIR
from app.api import detect, constellations, history, reports

app = FastAPI(
    title="StarMap AI - Backend API",
    description="Digital Image Processing (DIP) based Constellation Detection & Celestial Analysis Engine",
    version="1.0.0"
)

# Configure CORS Middleware for React frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow all origins for dev/testing
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static file routes for serve uploaded images and PDF reports
app.mount("/uploads", StaticFiles(directory=str(UPLOADS_DIR)), name="uploads")
app.mount("/reports", StaticFiles(directory=str(REPORTS_DIR)), name="reports")

# Include API Routers
app.include_router(detect.router)
app.include_router(constellations.router)
app.include_router(history.router)
app.include_router(reports.router)

@app.get("/")
def root_endpoint():
    return {
        "status": "online",
        "app": "StarMap AI Server",
        "version": "1.0.0",
        "docs_url": "/docs"
    }

@app.get("/api/health")
def health_check():
    return {"status": "healthy", "service": "starmap-ai-backend"}
