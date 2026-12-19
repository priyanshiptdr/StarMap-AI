import os
from pathlib import Path

# Base directories
BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent
BACKEND_DIR = Path(__file__).resolve().parent.parent.parent

# Storage paths
UPLOADS_DIR = BASE_DIR / "uploads"
REPORTS_DIR = BASE_DIR / "reports"
DB_PATH = BASE_DIR / "database" / "starmap.db"

# Ensure directories exist
os.makedirs(UPLOADS_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)

# Image processing configuration constants
MAX_IMAGE_SIZE = 1920 # Resize large images for optimal DIP processing speed
GAUSSIAN_BLUR_KERNEL = (5, 5)
STAR_MIN_AREA = 2     # Minimum pixel contour area to qualify as a star
STAR_MAX_AREA = 800   # Maximum area to exclude moon or huge light noise
MIN_CONFIDENCE_THRESHOLD = 0.45 # Minimum match score threshold
