from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from database.connection import BASE_DIR
from database.seed import init_db
from routes import upload, detect, constellation, report

# Initialize SQLite Database tables & seed catalog on application startup
init_db()

app = FastAPI(
    title="StarMap AI Backend API",
    description="FastAPI RESTful application for StarMap AI constellation detection & analysis",
    version="1.0.0"
)

# Enable CORS for React frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files routing
UPLOADS_DIR = BASE_DIR / "uploads"
REPORTS_DIR = BASE_DIR / "reports"
app.mount("/uploads", StaticFiles(directory=str(UPLOADS_DIR)), name="uploads")
app.mount("/reports", StaticFiles(directory=str(REPORTS_DIR)), name="reports")

# Include Routers
app.include_router(upload.router)
app.include_router(detect.router)
app.include_router(constellation.router)
app.include_router(report.router)

@app.get("/")
def root():
    return {
        "status": "online",
        "app": "StarMap AI REST API",
        "docs_url": "/docs"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
