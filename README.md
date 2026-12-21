<<<<<<< HEAD
# StarMap AI — Constellation DIP Detector

**StarMap AI** is a full-stack **Digital Image Processing (DIP)** application built for 3rd-year B.Tech Computer Science / Data Science students. It automatically detects star centroids from uploaded night sky photographs using **OpenCV** and **NumPy**, performs geometric shape matching against an **SQLite** celestial catalog, and generates downloadable PDF reports using **ReportLab**.

---

## 🚀 Key Features

- 🌌 **OpenCV Digital Image Processing Pipeline**:
  - Grayscale conversion & Gaussian noise suppression.
  - Morphological Top-Hat opening & adaptive thresholding for light pollution filtering.
  - Sub-pixel star spatial centroid extraction via OpenCV Image Moments ($M_{00}, M-[10], M-[01]$).
- 📐 **Geometric Pattern Matching**:
  - Invariant shape matching against database constellation templates (Orion, Ursa Major, Cassiopeia, Cygnus, Scorpius, Leo).
  - Normalizes star positions into $[0, 1]$ relative coordinates.
- 📄 **ReportLab PDF Generation**:
  - Downloads professional celestial audit reports with annotated star map overlays, detected centroid coordinates, and astronomical lore.
- 🎨 **Modern Deep-Space React UI**:
  - Built using React.js (Vite), Tailwind CSS, React Router, and Axios.
  - Interactive star visualizer canvas with raw vs. annotated toggle modes.

---

## 📁 Project Architecture & Folder Structure

```text
starmap-ai/
│
├── frontend/                     # React.js SPA Frontend (Vite + Tailwind CSS + Axios)
│   ├── src/
│   │   ├── components/           # Reusable UI Components (Navbar, Footer, ImageUploader, StarCanvas, ResultCard, HistoryTable)
│   │   ├── pages/                # Route Pages (Home, Detector, Library, History)
│   │   ├── services/             # Axios API Service Layer (api.js)
│   │   ├── App.jsx               # React Router layout setup
│   │   └── index.css             # Tailwind CSS & glassmorphic styling
│   └── vite.config.js            # Vite bundler & backend proxy config
│
├── backend/                      # Python FastAPI Backend
│   ├── app/
│   │   ├── api/                  # REST API Endpoints (detect.py, constellations.py, history.py, reports.py)
│   │   ├── core/                 # Config & paths (config.py)
│   │   ├── dip/                  # Core OpenCV Processing Engine
│   │   │   ├── preprocessor.py   # Noise reduction & binarization
│   │   │   ├── star_detector.py  # Contour detection & centroid moments
│   │   │   ├── pattern_matcher.py# Procrustes shape similarity matching
│   │   │   └── visualizer.py     # Drawing cyan stars & gold constellation lines
│   │   ├── database/             # SQLite connection & query models
│   │   └── utils/                # ReportLab PDF generator (pdf_generator.py)
│   ├── main.py                   # FastAPI server entry point
│   └── requirements.txt          # Backend dependencies
│
├── database/                     # SQLite Database
│   ├── starmap.db                # SQLite database file
│   └── seed_data.py              # Initialization & catalog seed script
│
├── reports/                      # Generated PDF celestial reports directory
├── uploads/                      # Uploaded & processed night sky images
└── README.md                     # Comprehensive project documentation
```

---

## 🛠️ Installation & Setup Guide

### 1. Backend Setup (FastAPI & OpenCV)

```bash
# Navigate to backend directory
cd backend

# Create & activate Python virtual environment
python -m venv venv

# On Windows:
.\venv\Scripts\activate

# On Linux/macOS:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run SQLite Database Seed Script (Run once from project root)
python ../database/seed_data.py

# Start FastAPI dev server
uvicorn app.main:app --reload --port 8000
```
FastAPI Interactive API Documentation will be available at: `http://localhost:8000/docs`

---

### 2. Frontend Setup (React.js & Vite)

```bash
# Open a new terminal and navigate to frontend directory
cd frontend

# Install Node dependencies
npm install

# Start Vite React development server
npm run dev
```
React Web Application will be available at: `http://localhost:5173`

---

## 🔬 How the DIP Algorithm Works

1. **Preprocessing (`preprocessor.py`)**:
   $$\text{Gray}(x,y) = 0.299R + 0.587G + 0.114B$$
   A $5 \times 5$ Gaussian Blur eliminates sensor noise. Morphological Top-Hat extraction isolates bright point-sources from non-uniform background haze.
2. **Star Centroid Extraction (`star_detector.py`)**:
   Using OpenCV spatial moments $M_{ij} = \sum_x \sum_y x^i y^j I(x,y)$, sub-pixel star centroids $(\bar{x}, \bar{y})$ are computed:
   $$\bar{x} = \frac{M_{10}}{M_{00}}, \quad \bar{y} = \frac{M_{01}}{M_{00}}$$
3. **Shape Similarity Matching (`pattern_matcher.py`)**:
   Extracted centroids are normalized to zero-mean and unit variance, then matched against DB constellation templates using rigid affine rotation and Procrustes distance metrics.
4. **Annotated Overlay (`visualizer.py`)**:
   Draws glowing cyan circles around detected stars and connects gold lines for matched constellation stars.

---

## 📡 API Endpoints Summary

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/api/detect` | Upload image, run OpenCV DIP pipeline, store result in SQLite |
| `GET` | `/api/constellations` | Get reference constellation catalog from SQLite |
| `GET` | `/api/constellations/{id}` | Get astronomical details for a specific constellation |
| `GET` | `/api/history` | List all historical scan detection logs |
| `DELETE` | `/api/history/{id}` | Delete a scan record from database |
| `GET` | `/api/reports/{id}/download` | Generate & download ReportLab PDF celestial report |

---

## 🎓 Academic Note
This project is designed with a clean, modular structure for easy code walkthroughs, viva explanations, and project demonstrations.
=======
# StarMap-AI
Full-stack Digital Image Processing (DIP) web app that detects stars from night-sky photos, identifies constellations via geometric matching, and exports PDF reports.
>>>>>>> 0f4c78308760f1026de345df4ee52aca2734156a
