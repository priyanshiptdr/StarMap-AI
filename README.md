# 🌌 StarMap AI – AI-Powered Constellation Detection & Sky Mapping

**Discover the universe through Digital Image Processing!**

StarMap AI is a full-stack Digital Image Processing (DIP) application that detects stars from uploaded night-sky images and identifies constellations using computer vision and geometric pattern matching.

Built using **Python, OpenCV, FastAPI, React.js, and SQLite**, the application extracts star centroids, compares detected patterns against a celestial catalog, visualizes identified constellations, and generates downloadable PDF reports.

---

## ✨ Key Features

### 1. Digital Image Processing
- Grayscale image conversion.
- Gaussian blur for noise reduction.
- Morphological Top-Hat transformation.
- Adaptive thresholding for star detection.
- Star centroid extraction using OpenCV Image Moments.

### 2. Constellation Pattern Matching
- Geometric matching of detected star patterns.
- Normalization of star coordinates.
- Shape similarity comparison against stored constellation templates.
- Supports reference patterns including Orion, Ursa Major, Cassiopeia, Cygnus, Scorpius, and Leo.

### 3. Interactive Star Visualization
- Interactive star map visualization.
- Annotated star detection results.
- Raw and processed image comparison.
- Constellation connections and highlighted star positions.

### 4. PDF Report Generation
- Downloadable celestial reports.
- Annotated star map overlays.
- Detected star centroid coordinates.
- Constellation information and astronomical descriptions.

### 5. Full-Stack Web Application
- React-based interactive frontend.
- FastAPI backend.
- SQLite database integration.
- REST API communication using Axios.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Frontend | React.js, Vite, Tailwind CSS |
| Backend | Python, FastAPI |
| Image Processing | OpenCV, NumPy |
| Database | SQLite |
| API Communication | Axios, REST API |
| PDF Generation | ReportLab |
| Routing | React Router |

---

## 📁 Project Structure

```text
StarMap-AI/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── index.css
│   ├── package.json
│   └── vite.config.js
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── dip/
│   │   │   ├── preprocessor.py
│   │   │   ├── star_detector.py
│   │   │   ├── pattern_matcher.py
│   │   │   └── visualizer.py
│   │   ├── database/
│   │   └── utils/
│   ├── main.py
│   └── requirements.txt
│
├── database/
│   └── seed_data.py
│
├── reports/
├── uploads/
└── README.md
```

---

## ⚙️ Installation & Setup

### Prerequisites

Make sure you have installed:

- Python 3.10+
- Node.js and npm
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/priyanshiptdr/StarMap-AI.git
cd StarMap-AI
```

### 2. Backend Setup

Navigate to the backend folder:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
.\venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Initialize the database if required:

```bash
python ../database/seed_data.py
```

Start the FastAPI server:

```bash
uvicorn app.main:app --reload --port 8000
```

Backend API documentation:

http://localhost:8000/docs

### 3. Frontend Setup

Open a new terminal and navigate to the frontend folder:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Frontend application:

http://localhost:5173

---

## 🔬 Digital Image Processing Workflow

StarMap AI uses a multi-stage image processing pipeline.

### Step 1: Image Preprocessing

The uploaded night-sky image is converted into grayscale and processed using Gaussian blur to reduce noise.

Grayscale conversion:

\[
Gray(x,y)=0.299R+0.587G+0.114B
\]

Morphological Top-Hat transformation helps isolate bright stars from uneven background illumination.

### Step 2: Star Detection and Centroid Extraction

OpenCV detects star regions and calculates their spatial moments.

The centroid coordinates are calculated using:

\[
\bar{x}=\frac{M_{10}}{M_{00}}
\]

\[
\bar{y}=\frac{M_{01}}{M_{00}}
\]

These coordinates represent the approximate center of each detected star region.

### Step 3: Constellation Pattern Matching

Detected star coordinates are normalized and compared with reference constellation templates.

Geometric similarity techniques are used to identify matching star patterns.

### Step 4: Visualization and Reporting

The application generates annotated star maps highlighting detected stars and matched constellation patterns.

The results can also be exported as PDF reports.

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/detect` | Upload and process a sky image |
| GET | `/api/constellations` | Retrieve constellation catalog |
| GET | `/api/constellations/{id}` | Retrieve constellation details |
| GET | `/api/history` | Retrieve detection history |
| DELETE | `/api/history/{id}` | Delete a detection record |
| GET | `/api/reports/{id}/download` | Download PDF report |

---

## 🎯 Project Objectives

- Apply Digital Image Processing concepts to astronomical images.
- Detect star locations using computer vision.
- Explore geometric pattern recognition.
- Build a complete full-stack application.
- Generate visual and downloadable detection reports.

---

## 🚀 Future Enhancements

- Integration with larger astronomical star catalogs.
- Improved constellation recognition accuracy.
- Real-time sky image processing.
- Advanced star classification techniques.
- Interactive celestial map exploration.
- Support for more constellations.

---

## 🎓 Academic Project

StarMap AI is developed as an academic project for understanding and implementing Digital Image Processing concepts through a practical full-stack application.

**Project Focus:** Digital Image Processing, Computer Vision, Geometric Pattern Matching, and Full-Stack Development.

---

## 👩‍💻 Author

**Priyanshi Patidar**

GitHub: [@priyanshiptdr](https://github.com/priyanshiptdr)

**Project:** [StarMap AI](https://github.com/priyanshiptdr/StarMap-AI)

---

⭐ If you find this project interesting, consider giving the repository a star!
