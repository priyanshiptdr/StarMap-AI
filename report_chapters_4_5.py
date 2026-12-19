import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import report_writer_helpers as rwh

def add_chapters_4_and_5(doc):
    print("Writing Chapters 4 and 5 (System Design, Mathematics, and Implementation)...")

    # =============================================================
    # CHAPTER 4: SYSTEM ANALYSIS AND DESIGN
    # =============================================================
    rwh.add_chapter_title("4", "SYSTEM ANALYSIS AND DESIGN")

    rwh.add_heading2("4.1 Layered System Architecture")
    rwh.add_body_p(
        "StarMap AI adopts a decoupled, multi-tiered enterprise architecture designed to maximize modularity, separation of concerns, "
        "and computational throughput. The system is partitioned into four synchronized architectural tiers: the Presentation Layer, "
        "the API Gateway and Reverse Proxy Layer, the Application Logic Layer, and the Data Persistence Layer. "
        "Figure 4.1 illustrates the detailed system architecture and component interactions."
    )

    rwh.add_figure("fig1_system_architecture.png", "4.1", "StarMap AI Multi-Tier Layered System Architecture and Component Model", width_inches=6.2)

    rwh.add_body_p(
        "A detailed technical walkthrough of each architectural tier demonstrates how data flows seamlessly across the system boundary:"
    )
    rwh.add_bullet_p("1. Presentation Tier (Client SPA): ", 
        "Constructed using React 19, Vite, and Tailwind CSS. The user interface maintains a reactive state model managed by React hooks (useState, useEffect, useContext). "
        "Key sub-components include: (a) ThemeProvider (managing accessible dark/light themes), (b) ImageUploader (handling drag-and-drop file ingestion and client MIME validation), "
        "(c) StarCanvas (an interactive dual-mode canvas allowing users to inspect raw vs. annotated pixel overlays), (d) ResultCard (displaying match confidence meters, "
        "brightest stars, and viewing seasons), and (e) ConstellationLibrary (an astronomical card browser).")
    rwh.add_bullet_p("2. API Gateway & Reverse Proxy Tier: ", 
        "The Vite development server incorporates an integrated HTTP reverse proxy operating on port 5173. Incoming frontend API calls matching patterns such as "
        "/detect-constellation, /upload-image, /constellations, and /download-report are transparently routed to the backend server on port 8000. "
        "This proxy configuration eliminates browser Cross-Origin Resource Sharing (CORS) preflight latencies and provides unified static file serving for /uploads and /reports.")
    rwh.add_bullet_p("3. Application Logic Tier (FastAPI Engine): ", 
        "The core compute engine is powered by Python FastAPI running under the Uvicorn ASGI server. It coordinates two major pipelines: "
        "(a) The OpenCV DIP Pipeline (responsible for reading, resizing, grayscale conversion, Gaussian filtering, CLAHE contrast expansion, Top-Hat morphology, "
        "OTSU thresholding, and sub-pixel centroid moment extraction); and (b) The Pattern & PDF Engine (responsible for relative coordinate normalization, "
        "rotational affine Procrustes alignment, skeleton drawing, and ReportLab PDF document compilation).")
    rwh.add_bullet_p("4. Data Persistence & File Storage Tier: ", 
        "Data persistence is split into relational metadata and binary media assets. Metadata is stored in a lightweight SQLite database (starmap.db) "
        "operating with Row factory indexing. Binary media—specifically raw uploaded night sky images and annotated detection overlays—are persisted in the "
        "uploads/ directory, while compiled PDF audit reports are stored in the reports/ directory.")

    rwh.add_heading2("4.2 System Flowchart and Workflow Logic")
    rwh.add_body_p(
        "The complete lifecycle of a celestial detection query—from initial file ingestion to final PDF report delivery—is governed by strict decision trees "
        "and error-handling mechanisms. Figure 4.2 presents the comprehensive system flowchart."
    )

    rwh.add_figure("fig2_system_flowchart.png", "4.2", "End-to-End Image Ingestion, DIP Filtering, and Decision Flowchart", width_inches=5.6)

    rwh.add_body_p(
        "As delineated in the flowchart, execution proceeds through three critical validation and decision gates: "
        "First, the incoming file format is verified against allowed MIME extensions (PNG, JPG, WEBP); invalid payloads trigger immediate HTTP 400 client alerts. "
        "Second, following contour analysis, the detected star centroid count is evaluated against a minimum threshold ($N \\ge 3$). If fewer than three centroids are detected "
        "(indicating heavy cloud cover or lens occlusion), the system activates a low-visibility fallback mechanism and issues an advisory alert. "
        "Third, during pattern matching, extracted stars are rotated across 12 discrete angles (30° increments) to identify the highest Procrustes similarity score against "
        "the SQLite catalog. Upon completion, the database record is inserted, the overlay image is written to disk, and the ReportLab PDF document is built."
    )

    rwh.add_heading2("4.3 Data Flow Analysis (DFD Level 0 and Level 1)")
    rwh.add_body_p(
        "Data Flow Diagrams (DFDs) model the transformation of data as it passes through system boundaries, sub-processes, and persistent data stores. "
        "Figure 4.3 depicts the Context Level 0 DFD, establishing the macro-level interaction between the external user entity, the central StarMap AI processing system, "
        "and the persistent SQLite data store."
    )

    rwh.add_figure("fig3_dfd_level0.png", "4.3", "Data Flow Diagram (DFD Level 0 — Context Level Diagram)", width_inches=6.0)

    rwh.add_body_p(
        "To examine internal algorithmic data transformations, Figure 4.4 presents the DFD Level 1 decomposition. "
        "The monolithic system is unbundled into five discrete sub-processes: Process 1.0 (Ingest & Validate Image), Process 2.0 (DIP Filter & Centroid Moments), "
        "Process 3.0 (Geometric Pattern Matcher), Process 4.0 (Star Skeleton Visualizer), and Process 5.0 (ReportLab PDF Generator), "
        "interacting with three distinct data stores: D1 (Uploads Directory), D2 (Constellations Catalog Table), and D3 (Detections Audit Table)."
    )

    rwh.add_figure("fig4_dfd_level1.png", "4.4", "Data Flow Diagram (DFD Level 1 — Detailed Sub-Process Decomposition)", width_inches=6.2)

    rwh.add_heading2("4.4 Object-Oriented Analysis and UML Modeling")
    rwh.add_body_p(
        "To ensure robust object-oriented software engineering standards, the system behavior and structure are modeled using standardized Unified Modeling Language (UML) specifications."
    )

    rwh.add_heading3("4.4.1 UML Use-Case Diagram")
    rwh.add_body_p(
        "Figure 4.5 illustrates the UML Use-Case Diagram. The primary actor, Student / Astronomer, interacts with seven use cases: "
        "UC-01 (Upload Night Sky Image), UC-02 (Run OpenCV DIP Centroid Extraction), UC-03 (Match Constellation Pattern), UC-04 (View Dual Star Canvas Overlay), "
        "UC-05 (Browse Constellation Library), UC-06 (View Historical Audit Logs), and UC-07 (Download ReportLab PDF Report). "
        "The diagram explicitly models <<include>> dependencies between image upload, DIP extraction, and pattern matching, as well as the <<extend>> relationship "
        "governing on-demand PDF report generation."
    )

    rwh.add_figure("fig5_use_case_diagram.png", "4.5", "UML Use-Case Diagram for StarMap AI Primary Actors and Operations", width_inches=6.0)

    rwh.add_heading3("4.4.2 UML Sequence Diagram")
    rwh.add_body_p(
        "Figure 4.6 models the temporal sequence of synchronous and asynchronous message exchanges during the execution of a constellation detection request. "
        "The sequence traces messages across five participating lifelines: User, React Client (Frontend), FastAPI Server (API Router), "
        "OpenCV DIP & Pattern Engine, and SQLite DB & PDF Builder."
    )

    rwh.add_figure("fig6_sequence_diagram.png", "4.6", "UML Sequence Diagram Illustrating Asynchronous Constellation Detection", width_inches=6.2)

    rwh.add_heading3("4.4.3 UML Activity Diagram")
    rwh.add_body_p(
        "Figure 4.7 illustrates the UML Activity Diagram, highlighting the sequential operational states of the computer vision engine, "
        "including decision branching and fallback logging when processing degraded night sky imagery."
    )

    rwh.add_figure("fig7_activity_diagram.png", "4.7", "UML Activity Diagram for OpenCV Digital Image Processing Execution", width_inches=5.6)

    rwh.add_heading3("4.4.4 UML Class Diagram")
    rwh.add_body_p(
        "Figure 4.8 presents the UML Class Diagram, defining the structural attributes, operations, and relationships between the core backend service classes: "
        "ImageProcessor, PatternMatcher, PDFReportBuilder, DBConnection, and DetectionRecord."
    )

    rwh.add_figure("fig8_class_diagram.png", "4.8", "UML Class and Object Relationship Diagram for Core Backend Modules", width_inches=6.2)

    rwh.add_heading2("4.5 Relational Database Design and Data Dictionary")
    rwh.add_body_p(
        "StarMap AI implements a clean, normalized relational database schema in SQLite (starmap.db). "
        "Figure 4.9 depicts the Entity-Relationship (ER) Schema, establishing foreign key cardinalities between uploaded image media, "
        "reference constellation catalog templates, and historical detection audit logs."
    )

    rwh.add_figure("fig9_er_diagram.png", "4.9", "Relational Database Entity-Relationship (ER) Schema Diagram", width_inches=6.0)

    rwh.add_body_p(
        "Tables 4.1, 4.2, and 4.3 provide the comprehensive Data Dictionaries for each relational entity in the database schema."
    )

    rwh.add_table_caption("4.1", "Relational Data Dictionary for 'constellations' Catalog Table")
    tbl_d1 = doc.add_table(rows=7, cols=5)
    headers_d1 = ["Column Name", "Data Type", "Constraint", "Default Value", "Description"]
    widths_d1 = [1.4, 0.9, 1.2, 0.9, 1.9]
    data_d1 = [
        ["id", "INTEGER", "PRIMARY KEY AUTOINCREMENT", "Auto", "Unique identifier for constellation record."],
        ["name", "TEXT", "NOT NULL UNIQUE", "None", "Common celestial name (e.g., Orion, Ursa Major)."],
        ["description", "TEXT", "NOT NULL", "None", "Astronomical history, mythology, and asterism notes."],
        ["brightest_star", "TEXT", "NOT NULL", "None", "Name and Bayer designation of alpha star (e.g., Rigel)."],
        ["best_viewing_season", "TEXT", "NOT NULL", "None", "Optimal terrestrial viewing season (e.g., Winter)."],
        ["pattern_template", "TEXT (JSON)", "NOT NULL", "None", "JSON payload containing normalized [0, 1] star points."]
    ]
    rwh.format_table(tbl_d1, widths_d1, headers_d1, data_d1)

    rwh.add_table_caption("4.2", "Relational Data Dictionary for 'uploads' Image Storage Table")
    tbl_d2 = doc.add_table(rows=7, cols=5)
    widths_d2 = [1.4, 0.9, 1.2, 0.9, 1.9]
    data_d2 = [
        ["id", "INTEGER", "PRIMARY KEY AUTOINCREMENT", "Auto", "Internal sequential upload record ID."],
        ["file_id", "TEXT", "NOT NULL UNIQUE", "None", "Cryptographic UUID string identifying image file."],
        ["filename", "TEXT", "NOT NULL", "None", "Sanitized disk filename stored in uploads/ directory."],
        ["filepath", "TEXT", "NOT NULL", "None", "Absolute filesystem path to raw image asset."],
        ["file_size", "INTEGER", "NOT NULL", "None", "Size of ingested image file in bytes."],
        ["uploaded_at", "TIMESTAMP", "DEFAULT CURRENT_TIMESTAMP", "CURRENT_TIMESTAMP", "UTC timestamp of image upload."]
    ]
    rwh.format_table(tbl_d2, widths_d2, headers_d1, data_d2)

    rwh.add_table_caption("4.3", "Relational Data Dictionary for 'detections' Audit Logs Table")
    tbl_d3 = doc.add_table(rows=11, cols=5)
    widths_d3 = [1.4, 0.9, 1.2, 0.9, 1.9]
    data_d3 = [
        ["id", "INTEGER", "PRIMARY KEY AUTOINCREMENT", "Auto", "Unique detection audit log identifier."],
        ["file_id", "TEXT", "NOT NULL", "None", "Foreign reference to uploads.file_id."],
        ["filename", "TEXT", "NOT NULL", "None", "Raw image filename associated with detection."],
        ["constellation_id", "INTEGER", "FOREIGN KEY", "NULL", "Reference to constellations.id."],
        ["constellation_name", "TEXT", "NOT NULL", "None", "Classified constellation name."],
        ["confidence_score", "REAL", "NOT NULL", "0.0", "Procrustes shape matching score between 0.0 and 1.0."],
        ["stars_detected_count", "INTEGER", "NOT NULL", "0", "Total number of star spatial centroids extracted."],
        ["processed_image_path", "TEXT", "NULLABLE", "NULL", "Disk path to annotated visual overlay image."],
        ["pdf_report_path", "TEXT", "NULLABLE", "NULL", "Disk path to generated ReportLab PDF document."],
        ["created_at", "TIMESTAMP", "DEFAULT CURRENT_TIMESTAMP", "CURRENT_TIMESTAMP", "UTC timestamp of completed detection."]
    ]
    rwh.format_table(tbl_d3, widths_d3, headers_d1, data_d3)

    rwh.add_heading2("4.6 Mathematical Formulation of the DIP Pipeline")
    rwh.add_body_p(
        "A distinguishing strength of StarMap AI is its rigorous mathematical foundation in classical Digital Image Processing. "
        "Figure 4.10 illustrates the five sequential mathematical stages executed during star centroid extraction."
    )

    rwh.add_figure("fig10_dip_pipeline_math.png", "4.10", "Digital Image Processing (DIP) Mathematical Stages & Moment Formulations", width_inches=6.2)

    rwh.add_body_p(
        "The mathematical transformations implemented across each stage are defined as follows:"
    )
    rwh.add_bullet_p("Stage 1: Grayscale Luminance Conversion: ", 
        "Color photographs are converted from Blue-Green-Red (BGR) color space to single-channel 8-bit luminance using the ITU-R BT.601 perceptual weighting formula (Equation 4.1):")
    rwh.add_body_p("        Gray(x, y) = 0.299 · R(x, y) + 0.587 · G(x, y) + 0.114 · B(x, y)                 (Equation 4.1)")

    rwh.add_bullet_p("Stage 2: Gaussian Low-Pass Noise Suppression: ", 
        "To attenuate high-frequency CMOS thermal noise, the grayscale image is convolved with a 2D isotropic Gaussian smoothing kernel $G(x, y)$ of size $5 \\times 5$ (Equation 4.2):")
    rwh.add_body_p("        G(x, y) = (1 / 2πσ²) · exp( - (x² + y²) / (2σ²) )                               (Equation 4.2)")

    rwh.add_bullet_p("Stage 3: Morphological Top-Hat Opening and CLAHE: ", 
        "Atmospheric light pollution manifests as a non-uniform, low-frequency background gradient. "
        "To extract localized, high-intensity stellar point sources, mathematical morphology Top-Hat opening is applied. "
        "Let $I(x, y)$ denote the contrast-enhanced image and $B$ represent an elliptical structuring element of diameter 15 pixels. "
        "The morphological opening $(I \\circ B)$ models the diffuse sky background. The Top-Hat transformation $T_h(I)$ subtracts the background (Equation 4.3):")
    rwh.add_body_p("        T_h(I) = I - (I ∘ B) = I - ( (I ⊖ B) ⊕ B )                                      (Equation 4.3)")
    rwh.add_body_p(
        "The final enhanced intensity array is generated by fusing CLAHE with the Top-Hat peaks: $I_{enh} = 0.6 \\cdot I_{CLAHE} + 0.4 \\cdot T_h(I)$."
    )

    rwh.add_bullet_p("Stage 4: OTSU Adaptive Binarization & Opening: ", 
        "Otsu's global thresholding algorithm computes the optimal intensity threshold $T^*$ that maximizes the between-class variance $\\sigma_B^2(T)$ (Equation 4.4):")
    rwh.add_body_p("        σ_B²(T*) = max [ ω₀(T) · ω₁(T) · (μ₀(T) - μ₁(T))² ]                            (Equation 4.4)")
    rwh.add_body_p(
        "A subsequent morphological opening with a $3 \\times 3$ elliptical structuring element eliminates residual sub-pixel salt-and-pepper noise specks."
    )

    rwh.add_bullet_p("Stage 5: Sub-Pixel Star Centroids via Spatial Image Moments: ", 
        "For each segmented star boundary contour, continuous image intensity distribution moments $M_{pq}$ are computed via discrete summation (Equation 4.5):")
    rwh.add_body_p("        M_pq = ∑ ∑  x^p · y^q · I(x, y)                                                 (Equation 4.5)")
    rwh.add_body_p(
        "Here, $M_{00}$ represents the total zero-order moment (area/total flux of the star candidate). "
        "The first-order spatial moments $M_{10}$ and $M_{01}$ capture intensity-weighted spatial distributions along the x and y axes. "
        "Sub-pixel centroid coordinates $(\\bar{x}, \\bar{y})$ are determined by Equation 4.6:"
    )
    rwh.add_body_p("        x̄ = M₁₀ / M₀₀  ,       ȳ = M₀₁ / M₀₀                                           (Equation 4.6)")

    rwh.add_bullet_p("Stage 6: Coordinate Normalization and Procrustes Shape Matching: ", 
        "To achieve scale invariance, the 2D centroid point set $P = \\{ (x_i, y_i) \\}_{i=1}^N$ is translated to its origin and normalized to unit variance (Equation 4.7):")
    rwh.add_body_p("        μ = (1 / N) ∑ P_i   ,      Z_i = (P_i - μ) / max( || P_i - μ || )               (Equation 4.7)")
    rwh.add_body_p(
        "To achieve planar rotational invariance, normalized candidate points $Z$ are transformed across 12 discrete angular orientations $\\theta_k = k \\cdot (2\\pi / 12)$ "
        "using 2D orthogonal rotation matrices $R(\\theta_k)$ (Equation 4.8):"
    )
    rwh.add_body_p("        R(θ) = [ [cos θ, -sin θ], [sin θ, cos θ] ]   ,    Z_rot = Z · R(θ)^T            (Equation 4.8)")
    rwh.add_body_p(
        "The Procrustes shape similarity score $S$ between catalog template points $Z_{tmpl}$ and candidate points is evaluated via mean Euclidean distance error (Equation 4.9):"
    )
    rwh.add_body_p("        Error = (1 / M) ∑ min || Z_tmpl,i - Z_rot,j ||  ,   Score = max(0.0, 1.0 - (Error · 1.6))    (Equation 4.9)")

    rwh.add_heading2("4.7 UI/UX Wireframes and Interface Design System")
    rwh.add_body_p(
        "The user experience is engineered around a modern, deep-space glassmorphism aesthetic inspired by astrophysical observatories. "
        "Figures 4.11, 4.12, and 4.13 showcase the UI/UX wireframes for the three primary views of the application."
    )

    rwh.add_figure("fig11_wireframe_landing.png", "4.11", "UI/UX Wireframe — Modern Deep-Space Landing and Home Page", width_inches=6.0)
    rwh.add_body_p(
        "Figure 4.11 illustrates the Landing Page wireframe, featuring a hero callout with direct file drag-and-drop triggers, project documentation links, "
        "and architectural highlight cards explaining OpenCV Top-Hat morphology, invariant matching, and ReportLab PDF reporting."
    )

    rwh.add_figure("fig12_wireframe_detector.png", "4.12", "UI/UX Wireframe — Interactive Star Detector Canvas and ResultCard", width_inches=6.0)
    rwh.add_body_p(
        "Figure 4.12 depicts the core Constellation Detector Dashboard. The left column houses the Drag-and-Drop Image Uploader with progress indicators. "
        "The right column renders the interactive StarCanvas with instantaneous toggle buttons allowing users to switch between the raw night sky photograph "
        "and the annotated detection overlay with glowing cyan centroid rings and golden constellation skeleton lines. "
        "The bottom row renders the ResultCard displaying the classified constellation name (e.g., ORION), total detected stars, "
        "a visual confidence gauge (95.2%), and a direct trigger to download the ReportLab PDF celestial report."
    )

    rwh.add_figure("fig15_wireframe_library.png", "4.13", "UI/UX Wireframe — Constellation Reference Catalog Library Browser", width_inches=6.0)
    rwh.add_body_p(
        "Figure 4.13 shows the Constellation Reference Library view, allowing students to explore catalog templates, alpha star classifications, "
        "and optimal seasonal viewing windows stored in SQLite."
    )


    # =============================================================
    # CHAPTER 5: TECHNOLOGY STACK AND IMPLEMENTATION
    # =============================================================
    rwh.add_chapter_title("5", "TECHNOLOGY STACK AND IMPLEMENTATION")

    rwh.add_heading2("5.1 Technology Stack Selection and Architectural Rationale")
    rwh.add_body_p(
        "Every library and framework integrated into StarMap AI was chosen based on strict performance, maintainability, and educational criteria:"
    )
    rwh.add_bullet_p("1. Python 3.12 & FastAPI: ", 
        "Python is the preeminent language for scientific computing and computer vision. FastAPI was selected over traditional Flask or Django because of its "
        "native asynchronous support (asyncio), automatic OpenAPI/Swagger interactive documentation generation, and high-performance Pydantic v2 data validation.")
    rwh.add_bullet_p("2. OpenCV (Open Source Computer Vision Library) & NumPy: ", 
        "OpenCV represents the industry standard for optimized C++ computer vision routines exposed via Python bindings. NumPy enables vectorized tensor and matrix operations, "
        "essential for sub-millisecond coordinate rotations and moment calculations.")
    rwh.add_bullet_p("3. ReportLab Platypus Engine: ", 
        "ReportLab provides enterprise-grade programmatic PDF generation, supporting customizable stylesheets, flowing canvas layouts, embedded JPEG imagery, "
        "and dynamic tables without requiring headless Chrome or heavyweight web browser rendering engines.")
    rwh.add_bullet_p("4. React 19 & Vite: ", 
        "React provides a declarative component model ideal for dynamic canvas manipulations. Vite offers instantaneous Hot Module Replacement (HMR) and a lightning-fast "
        "Rollup-based production build system, delivering bundle build times under 1 second.")
    rwh.add_bullet_p("5. SQLite 3: ", 
        "A zero-configuration, serverless, self-contained SQL database engine embedded directly within Python, guaranteeing zero external database installation overhead.")

    rwh.add_heading2("5.2 Project Directory Architecture")
    rwh.add_body_p(
        "StarMap AI enforces strict separation between backend computer vision logic and frontend presentation components. "
        "The repository structure is organized as follows:"
    )

    dir_structure_code = (
        "starmap-ai/\n"
        "|-- frontend/                     # React 19 Single Page Application\n"
        "|   |-- src/\n"
        "|   |   |-- components/           # Navbar, ImageUploader, StarCanvas, ResultCard\n"
        "|   |   |-- pages/                # Home, Detector, About, History, Library\n"
        "|   |   |-- services/             # Axios API client (api.js)\n"
        "|   |   |-- App.jsx               # React Router layout setup\n"
        "|   |   `-- index.css             # Tailwind CSS & glassmorphic styles\n"
        "|   `-- vite.config.js            # Reverse proxy configuration\n"
        "|-- backend/                      # Python FastAPI REST Backend\n"
        "|   |-- main.py                   # Server entry point & CORS configuration\n"
        "|   |-- routes/                   # Endpoint routers (detect.py, upload.py, report.py)\n"
        "|   |-- services/                 # Business logic (image_processing.py, pattern_matching.py)\n"
        "|   |-- database/                 # SQLite connection & seed catalog scripts\n"
        "|   |-- utils/                    # ReportLab PDF builder (pdf_builder.py)\n"
        "|   `-- requirements.txt          # Python dependencies\n"
        "|-- database/starmap.db           # Persistent SQLite database file\n"
        "|-- uploads/                      # Ingested raw images & annotated overlays\n"
        "`-- reports/                      # Generated celestial audit PDF reports"
    )
    rwh.add_code_block(dir_structure_code)

    rwh.add_heading2("5.3 Core OpenCV DIP Pipeline Implementation")
    rwh.add_body_p(
        "The image processing engine is encapsulated in backend/services/image_processing.py. "
        "The following verified Python implementation demonstrates the exact Top-Hat filtering, thresholding, and moment-based centroid detection logic:"
    )

    code_dip = (
        "# backend/services/image_processing.py (Excerpt)\n"
        "def enhance_contrast(gray_img: np.ndarray) -> np.ndarray:\n"
        "    \"\"\"Applies CLAHE and Morphological Top-Hat opening to isolate stars.\"\"\"\n"
        "    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))\n"
        "    clahe_img = clahe.apply(gray_img)\n"
        "    \n"
        "    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))\n"
        "    tophat_img = cv2.morphologyEx(clahe_img, cv2.MORPH_TOPHAT, kernel)\n"
        "    \n"
        "    return cv2.addWeighted(clahe_img, 0.6, tophat_img, 0.4, 0)\n"
        "\n"
        "def detect_stars(binary_mask: np.ndarray, gray_img: np.ndarray) -> List[Dict]:\n"
        "    \"\"\"Extracts sub-pixel star centroids using spatial image moments.\"\"\"\n"
        "    contours, _ = cv2.findContours(binary_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)\n"
        "    detected_stars = []\n"
        "    for cnt in contours:\n"
        "        if 2.0 <= cv2.contourArea(cnt) <= 900.0:\n"
        "            M = cv2.moments(cnt)\n"
        "            if M['m00'] != 0:\n"
        "                cX = float(M['m10'] / M['m00'])\n"
        "                cY = float(M['m01'] / M['m00'])\n"
        "                detected_stars.append({'x': cX, 'y': cY, 'area': M['m00']})\n"
        "    return sorted(detected_stars, key=lambda s: s['area'], reverse=True)"
    )
    rwh.add_code_block(code_dip)

    rwh.add_heading2("5.4 Geometric Pattern Matcher Engine Implementation")
    rwh.add_body_p(
        "Rotational invariance is achieved via backend/services/pattern_matching.py. "
        "Extracted star coordinates are centered to zero mean and evaluated across discrete rotational matrices against stored templates:"
    )

    code_match = (
        "# backend/services/pattern_matching.py (Excerpt)\n"
        "def compute_pattern_similarity(template_pts: np.ndarray, candidate_pts: np.ndarray) -> float:\n"
        "    \"\"\"Computes rotational affine Procrustes similarity score.\"\"\"\n"
        "    norm_tmpl = normalize_point_set(template_pts)\n"
        "    norm_sample = normalize_point_set(candidate_pts[:len(template_pts)])\n"
        "    best_score = 0.0\n"
        "    \n"
        "    for angle in np.linspace(0, 2 * np.pi, 12, endpoint=False):\n"
        "        rot_mat = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])\n"
        "        rotated_sample = norm_sample @ rot_mat.T\n"
        "        \n"
        "        distances = np.linalg.norm(norm_tmpl[:, None, :] - rotated_sample[None, :, :], axis=2)\n"
        "        mean_error = np.mean(np.min(distances, axis=1))\n"
        "        score = max(0.0, 1.0 - (mean_error * 1.6))\n"
        "        if score > best_score:\n"
        "            best_score = score\n"
        "    return float(best_score)"
    )
    rwh.add_code_block(code_match)

    rwh.add_heading2("5.5 ReportLab Automated PDF Audit Engine Implementation")
    rwh.add_body_p(
        "The automated celestial reporting service in backend/utils/pdf_builder.py compiles an executive audit document containing "
        "detection metadata, brightest stars, viewing seasons, astronomical lore, and the annotated visual overlay."
    )

    rwh.add_heading2("5.6 REST API Routing and Endpoints Specification")
    rwh.add_body_p(
        "The communication contract between the client frontend and FastAPI backend is governed by RESTful endpoints summarized in Table 5.1."
    )

    rwh.add_table_caption("5.1", "FastAPI REST API Routing Specification and HTTP Request Contract")
    tbl_api = doc.add_table(rows=7, cols=5)
    headers_api = ["HTTP Method", "Endpoint URI", "Request Payload", "Response Format", "Description"]
    widths_api = [1.0, 1.6, 1.2, 1.1, 1.4]
    data_api = [
        ["POST", "/detect-constellation", "multipart/form-data (image)", "JSON (detection result)", "Uploads image, executes DIP engine, stores record."],
        ["POST", "/upload-image", "multipart/form-data (image)", "JSON (file_id, path)", "Uploads raw image and records metadata in SQLite."],
        ["GET", "/constellations", "None", "JSON (catalog list)", "Retrieves reference catalog of all supported constellations."],
        ["GET", "/constellation/{id}", "Path Parameter (id: int)", "JSON (constellation detail)", "Retrieves astronomical lore for a specific constellation."],
        ["GET", "/download-report", "Query Param (detection_id)", "application/pdf (binary)", "Builds and serves downloadable ReportLab PDF report."],
        ["GET", "/health", "None", "JSON (status: 'healthy')", "Liveness probe for backend server monitoring."]
    ]
    rwh.format_table(tbl_api, widths_api, headers_api, data_api)

    rwh.add_heading2("5.7 Frontend Single-Page Application (SPA) Implementation")
    rwh.add_body_p(
        "The React 19 frontend is implemented with modular component architecture. "
        "The central interactive canvas (StarCanvas.jsx) renders the ingested night sky photograph using HTML5 Canvas primitives. "
        "When the user toggles 'Annotated Overlay', the component dynamically renders cyan halo rings around each moment centroid "
        "and draws connecting golden asterism skeleton vectors, providing an engaging, high-tech visual feedback loop."
    )

print("Chapters 4 and 5 written successfully.")
