import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import report_writer_helpers as rwh

def add_chapters_1_to_3(doc):
    print("Writing Chapters 1, 2, and 3...")

    # =============================================================
    # CHAPTER 1: INTRODUCTION
    # =============================================================
    rwh.add_chapter_title("1", "INTRODUCTION")

    rwh.add_heading2("1.1 Project Background and Historical Context")
    rwh.add_body_p(
        "For millennia, humanity has looked toward the night sky to navigate track the passage of agricultural seasons, "
        "and formulate mythological narratives. Ancient civilizations—ranging from Babylonian and Greek astronomers to Indian and Mayan cartographers—meticulously "
        "cataloged stellar groupings into asterisms and constellations. In contemporary times, the International Astronomical Union (IAU) recognizes "
        "88 standardized constellations that partition the celestial sphere into well-defined geometrical sectors. "
        "However, historically, the identification of constellations required decades of observational training, paper star charts (planispheres), "
        "and dark sky sites devoid of anthropogenic illumination."
    )
    rwh.add_body_p(
        "Over the past decade, the democratization of high-resolution digital imaging sensors in consumer electronics—such as smartphones with dedicated "
        "night modes, mirrorless systems, and digital single-lens reflex (DSLR) cameras—has empowered millions of amateur stargazers and undergraduate "
        "students to capture stunning photographs of the nocturnal cosmos. Yet, despite possessing high-fidelity photographic hardware, the overwhelming "
        "majority of amateur astrophotographers lack the domain-specific celestial knowledge necessary to interpret the spatial patterns recorded on their sensors. "
        "While computer vision has revolutionized facial recognition, medical imaging, and autonomous driving, consumer-grade automated astrometric pattern "
        "classification remains scarce, complex, or heavily reliant on proprietary cloud-based services."
    )

    rwh.add_heading2("1.2 Problem Statement")
    rwh.add_body_p(
        "Automated celestial star pattern recognition from terrestrial photographs represents an extraordinarily challenging inverse problem in Digital Image Processing (DIP). "
        "When an amateur stargazer captures a night sky photograph using a smartphone or entry-level camera, the raw digital image is corrupted by severe optical and environmental degradations:"
    )
    rwh.add_bullet_p("1. Severe Light Pollution Gradients: ", "Urban and suburban night skies exhibit non-uniform background glow from street lamps and atmospheric scattering, obscuring low-magnitude stars and producing heavy background intensity variance.")
    rwh.add_bullet_p("2. High-Frequency Thermal Sensor Noise: ", "Long-exposure night photography causes digital CMOS/CCD camera sensors to accumulate significant thermal noise, hot pixels, and salt-and-pepper grain artifacts that mimic faint stellar centroids.")
    rwh.add_bullet_p("3. Optical Distortion and Lens Vignetting: ", "Consumer-grade optical lenses introduce radial barrel distortion and edge vignetting, attenuating brightness toward the frame borders.")
    rwh.add_bullet_p("4. Arbitrary 2D Planar Rotation and Scale: ", "Unlike fixed astronomical observatories with equatorial mounts aligned to Earth's polar axis, handheld camera shots are captured at arbitrary viewing angles, field-of-view focal lengths, and camera orientations.")
    rwh.add_bullet_p("5. Computational and Architectural Inefficiencies: ", "Existing open-source plate-solvers (e.g., Astrometry.net) require heavy server backends, gigabytes of pre-indexed index files, or slow remote HTTP upload round-trips, making them impractical for local classroom demonstrations, viva presentations, or offline fieldwork.")
    rwh.add_body_p(
        "Consequently, there is a compelling need for an autonomous, deterministic, and lightweight software platform capable of ingesting raw night sky photos, "
        "executing robust digital image processing filtering, computing sub-pixel star centroids, and identifying constellation patterns using rotation-invariant "
        "mathematical matching—all within a modern, responsive web application."
    )

    rwh.add_heading2("1.3 Motivation")
    rwh.add_body_p(
        "The motivation behind StarMap AI stems from the intersection of computational digital image processing, educational technology, and observational astronomy. "
        "As 3rd-year B.Tech Computer Science and Data Science students, our objective was to bridge the gap between abstract mathematical image processing theory "
        "(such as spatial moments, morphological filtering, and Procrustes shape alignment) and tangible, real-world full-stack engineering."
    )
    rwh.add_body_p(
        "Furthermore, modern artificial intelligence curricula often overemphasize opaque deep learning models without imparting foundational digital image processing "
        "rigor. Deep neural networks applied to star detection require tens of thousands of labeled training images, suffer from catastrophic failure when presented "
        "with out-of-distribution optical noise, and consume gigabytes of GPU memory. In contrast, classical digital image processing algorithms based on spatial "
        "moments and mathematical morphology offer deterministic performance, mathematical transparency, sub-second latency on standard consumer laptops, "
        "and complete explainability—ideal attributes for viva defense, scientific reproducibility, and educational engagement."
    )

    rwh.add_heading2("1.4 Project Objectives")
    rwh.add_body_p(
        "The core engineering and academic objectives of the StarMap AI project are defined as follows:"
    )
    rwh.add_bullet_p("Objective 1 (OpenCV DIP Engine): ", "Design and implement a robust digital image processing pipeline using OpenCV and NumPy capable of filtering digital sensor noise, isolating star point sources via Top-Hat morphology, and extracting sub-pixel centroids using spatial image moments (M00, M10, M01).")
    rwh.add_bullet_p("Objective 2 (Rotation-Invariant Shape Matcher): ", "Develop a geometric pattern-matching algorithm utilizing zero-mean, unit-variance relative coordinate normalization and Procrustes affine shape similarity metrics to classify constellations independently of camera tilt or orientation.")
    rwh.add_bullet_p("Objective 3 (Relational Celestial Catalog): ", "Architect a lightweight, self-seeding SQLite database storing reference star geometries, alpha star descriptions, and historical lore for major constellations (Orion, Ursa Major, Cassiopeia, Leo, Scorpius).")
    rwh.add_bullet_p("Objective 4 (Full-Stack REST Architecture): ", "Construct a decoupled client-server architecture utilizing Python FastAPI for the asynchronous RESTful backend and React 19 with Vite and Tailwind CSS for a high-performance single-page frontend application.")
    rwh.add_bullet_p("Objective 5 (Interactive Visualization Canvas): ", "Build an interactive dual-mode canvas allowing users to toggle seamlessly between raw astrophotographs and annotated detection overlays featuring glowing cyan star markers, golden asterism skeleton lines, and diagnostic banners.")
    rwh.add_bullet_p("Objective 6 (Automated PDF Celestial Audit): ", "Integrate ReportLab to automatically generate and serve downloadable, publication-grade celestial analysis PDF reports containing detection metadata, star coordinates, and astronomical history.")

    rwh.add_heading2("1.5 Scope of the Project")
    rwh.add_body_p(
        "The functional scope of the StarMap AI system encompasses:"
    )
    rwh.add_bullet_p("• Ingestion & Validation: ", "Support for digital night sky photographs in PNG, JPG, JPEG, and WEBP formats with automated resolution downsampling up to 1200 px to ensure real-time responsiveness.")
    rwh.add_bullet_p("• Constellation Coverage: ", "Primary detection and geometric templates for five marquee constellations: Orion (The Hunter), Ursa Major (The Great Bear / Big Dipper), Cassiopeia (The Queen), Leo (The Lion), and Scorpius (The Scorpion).")
    rwh.add_bullet_p("• Real-Time Processing: ", "Sub-second end-to-end execution (< 500 ms) from initial image upload to canvas rendering on standard dual-core consumer hardware.")
    rwh.add_bullet_p("• Automated Data Persistence: ", "Automatic logging of all image uploads, extracted centroid sets, confidence scores, and timestamps in SQLite.")
    rwh.add_body_p(
        "Operational boundaries: The system is designed for wide-field night sky photographs containing prominent asterisms. Extremely deep-sky narrow-band "
        "telescopic captures (e.g., planetary nebulae) and heavily overcast skies devoid of visible stars fall outside the detection envelope."
    )

    rwh.add_heading2("1.6 Intended Users and Stakeholders")
    rwh.add_body_p("The primary beneficiaries and target user groups for StarMap AI include:")
    rwh.add_bullet_p("1. Undergraduate Engineering & Data Science Students: ", "Provides a complete, modular, and mathematically rigorous reference architecture for Digital Image Processing and Computer Vision coursework.")
    rwh.add_bullet_p("2. Amateur Astrophotographers & Stargazers: ", "Enables rapid field identification of star clusters and constellations from smartphone night-mode shots without complex manual astrometry.")
    rwh.add_bullet_p("3. Academic Instructors & Science Educators: ", "Serves as an interactive teaching tool for explaining spatial moments, adaptive thresholding, and coordinate normalization in classroom demonstrations.")
    rwh.add_bullet_p("4. University Viva Examination Board: ", "Demonstrates robust software engineering principles, full-stack separation of concerns, and reproducible empirical validation.")

    rwh.add_heading2("1.7 Expected Outcomes and Deliverables")
    rwh.add_body_p(
        "Upon full execution, StarMap AI delivers: (1) A fully functional, production-ready web application running locally via FastAPI and Vite; "
        "(2) A deterministic OpenCV computer vision engine capable of extracting star centroids with sub-pixel spatial accuracy; "
        "(3) An automated ReportLab PDF audit generator yielding downloadable celestial reports; and (4) Comprehensive technical documentation "
        "and architectural diagrams ready for university evaluation."
    )

    rwh.add_heading2("1.8 Organization of the Report")
    rwh.add_body_p(
        "The remainder of this report is organized as follows: Chapter 2 reviews contemporary astrometric systems, classical DIP methods, and identifies the engineering research gap. "
        "Chapter 3 defines the comprehensive functional and non-functional requirements. Chapter 4 provides extensive system analysis, architectural models, UML diagrams, "
        "database schemas, and mathematical DIP formulations. Chapter 5 details the technology stack and software implementation. Chapter 6 presents the testing strategy "
        "and verified test cases. Chapter 7 analyzes experimental detection results, performance benchmarks, and visual overlays. Finally, Chapter 8 summarizes achievements "
        "and outlines the future development roadmap."
    )


    # =============================================================
    # CHAPTER 2: LITERATURE REVIEW AND EXISTING SYSTEMS
    # =============================================================
    rwh.add_chapter_title("2", "LITERATURE REVIEW AND EXISTING SYSTEMS")

    rwh.add_heading2("2.1 Survey of Existing Astrometric and Planetarium Solutions")
    rwh.add_body_p(
        "Automated celestial recognition has historically evolved along two divergent paradigms: blind astrometric plate solving for research observatories, "
        "and interactive planetarium software for educational visualization. In this section, we review the state-of-the-art implementations in both domains, "
        "as well as emerging machine learning methodologies."
    )

    rwh.add_heading3("2.1.1 Astrometry.net (Geometric Hash-Code Plate Solving)")
    rwh.add_body_p(
        "Astrometry.net, developed by Lang et al. (2010), is widely regarded as the gold standard in blind astronomical plate solving. "
        "The system takes an arbitrary celestial photograph with unknown scale, orientation, and sky coordinates, and returns pointing coordinates (Right Ascension and Declination). "
        "Its underlying algorithm identifies bright point sources and organizes stars into four-star groupings termed 'quads'. For each quad, the relative geometric proportions "
        "are mapped into a scale-invariant and rotation-invariant 4-dimensional geometric hash code. These hash codes are looked up against massive pre-computed k-d trees "
        "derived from the USNO-B or Gaia star catalogs."
    )
    rwh.add_body_p(
        "While Astrometry.net is extraordinarily powerful, it suffers from significant drawbacks for educational and lightweight applications: "
        "(1) It requires a massive local installation (> 30 GB of index files) or relies on an external cloud REST API subject to rate limiting and network latency; "
        "(2) The code base is tightly coupled to Linux C/Python binaries and is complex to configure on standard Windows desktop environments; and "
        "(3) It solves for equatorial coordinate grids rather than recognizing common human-perceived constellation asterisms with educational lore."
    )

    rwh.add_heading3("2.1.2 Interactive Planetarium Engines (Stellarium and Google Sky)")
    rwh.add_body_p(
        "Stellarium is an open-source virtual planetarium that renders a realistic 3D night sky using OpenGL. It calculates ephemeris positions of stars, planets, and constellations "
        "in real time based on geographic observer coordinates and UTC timestamps. Similarly, mobile applications such as Google Sky Map, Star Walk, and SkyView utilize "
        "onboard smartphone hardware—specifically MEMS gyroscopes, accelerometers, and magnetometers—to render constellation overlays in augmented reality (AR)."
    )
    rwh.add_body_p(
        "Critically, however, planetarium software does not perform digital image processing on user-uploaded photographs. "
        "If a user photographs the night sky and uploads the static JPEG image, Stellarium cannot ingest the photograph, extract star centroids, or classify the pattern. "
        "These applications are simulation engines rather than computer vision detectors."
    )

    rwh.add_heading3("2.1.3 Deep Learning and Convolutional Neural Networks (CNNs)")
    rwh.add_body_p(
        "With the rapid ascent of deep learning, several academic researchers have explored training Convolutional Neural Networks (e.g., YOLO, ResNet, and Faster R-CNN) "
        "to detect constellations directly from pixel arrays. While deep learning excels in dense object detection with textured surfaces (such as vehicle or face detection), "
        "its application to sparse point-source star fields presents fundamental theoretical limitations: "
        "(1) Stars are essentially sub-pixel impulse point sources lacking internal color texture or distinctive edge features; "
        "(2) Convolutional kernels apply spatial pooling operations that often eliminate faint, single-pixel star centroids; "
        "(3) Training requires tens of thousands of manually annotated night sky images across varied focal lengths, which do not exist in standard computer vision datasets; and "
        "(4) Deep networks are computationally heavy, requiring dedicated CUDA GPUs that are inaccessible in lightweight browser-based client environments."
    )

    rwh.add_heading2("2.2 Limitations of Contemporary Systems")
    rwh.add_body_p(
        "A rigorous review of the existing technological landscape reveals four major limitations that current solutions fail to address:"
    )
    rwh.add_bullet_p("1. High Latency and Network Dependency: ", "Most plate solvers require active internet connections to query remote servers, introducing latencies ranging from 5 to 45 seconds per image query.")
    rwh.add_bullet_p("2. Inability to Process Consumer Astrophotography: ", "Tools designed for professional observatories fail when presented with smartphone night photos corrupted by street lighting, lens flare, or hand-shake motion blur.")
    rwh.add_bullet_p("3. Black-Box Opacity: ", "Deep learning approaches cannot provide mathematical justification for why a specific constellation was selected, rendering them unsuitable for viva examinations that demand algorithmic transparency.")
    rwh.add_bullet_p("4. Absence of Structured Academic Reporting: ", "None of the existing consumer tools synthesize image processing metrics, detected centroids, and constellation mythology into downloadable audit documentation.")

    rwh.add_heading2("2.3 Comparative Analysis Matrix")
    rwh.add_body_p(
        "Table 2.1 presents a comprehensive comparative evaluation of StarMap AI against the three predominant paradigms in contemporary celestial computing."
    )

    rwh.add_table_caption("2.1", "Comparative Evaluation Matrix: StarMap AI vs Contemporary Celestial Systems")
    tbl_comp = doc.add_table(rows=9, cols=5)
    headers_comp = ["Evaluation Parameter", "Astrometry.net", "Stellarium", "CNN / Deep Learning", "StarMap AI (Proposed)"]
    widths_comp = [1.8, 1.1, 1.1, 1.1, 1.2]
    data_comp = [
        ["Processing Paradigm", "Geometric Quads Hash", "3D OpenGL Simulation", "Deep ConvNet Feature Maps", "OpenCV DIP & Moments"],
        ["Input Ingestion", "Raw FITS / Image", "None (Internal Ephemeris)", "Image Pixel Arrays", "Standard PNG / JPG / WEBP"],
        ["Hardware Footprint", "Heavy (> 30 GB Index)", "Moderate (OpenGL GPU)", "Very Heavy (CUDA GPU)", "Lightweight (< 100 MB RAM)"],
        ["Network Dependency", "Cloud API Dependent", "Offline (Once Installed)", "Offline / Cloud Hybrid", "100% Local / Zero Cloud"],
        ["Rotational Invariance", "Full 360° Planar", "Time/Location Coupled", "Requires Augmentation", "12-Step Affine Procrustes"],
        ["Execution Latency", "5.0s – 45.0s (Remote)", "Real-time (60 FPS)", "1.5s – 8.0s (GPU dependent)", "< 450 ms (Local CPU)"],
        ["Viva Explainability", "Complex C Hash Codes", "Astronomical Formulas", "Low (Black-Box Weights)", "High (Mathematical Moments)"],
        ["Automated PDF Audit", "No (Text FITS Header)", "No (Screen Capture Only)", "No", "Yes (ReportLab Engine)"]
    ]
    rwh.format_table(tbl_comp, widths_comp, headers_comp, data_comp)

    rwh.add_heading2("2.4 Identified Research and Engineering Gap")
    rwh.add_body_p(
        "The comparative analysis clearly delineates a critical engineering gap: there exists no unified, lightweight, local-first software system "
        "that combines classical Digital Image Processing (noise reduction, Top-Hat background isolation, and spatial centroid moments) with invariant "
        "geometric shape matching and automated PDF celestial reporting. StarMap AI directly fills this void by delivering an end-to-end, deterministic, "
        "and academically verifiable solution specifically tailored for undergraduate engineering education and amateur astrophotography."
    )


    # =============================================================
    # CHAPTER 3: PROPOSED SYSTEM AND REQUIREMENTS ANALYSIS
    # =============================================================
    rwh.add_chapter_title("3", "PROPOSED SYSTEM AND REQUIREMENTS ANALYSIS")

    rwh.add_heading2("3.1 Overview of Proposed Solution")
    rwh.add_body_p(
        "To resolve the limitations identified in Chapter 2, StarMap AI proposes a decoupled, three-tier client-server architecture engineered for high speed, "
        "mathematical transparency, and responsive user interaction. The system architecture segregates responsibilities across:"
    )
    rwh.add_bullet_p("1. Presentation Tier (React 19 SPA): ", "A modern, deep-space themed interface featuring drag-and-drop file upload, dual-mode interactive canvas visualization, real-time match confidence gauges, and catalog browsing.")
    rwh.add_bullet_p("2. Application Logic Tier (FastAPI REST Backend): ", "An asynchronous Python service that orchestrates OpenCV computer vision routines, mathematical moment computations, template shape alignment, and ReportLab PDF compilation.")
    rwh.add_bullet_p("3. Data Persistence Tier (SQLite Database & File System): ", "An embedded relational database storing normalized star coordinates, alpha star lore, and historical scan detection records, accompanied by structured local file directories for image and PDF storage.")

    rwh.add_heading2("3.2 Functional Requirements Specification")
    rwh.add_body_p(
        "Functional requirements delineate the specific software capabilities, algorithmic operations, and data transformations that the system must perform. "
        "Table 3.1 details the functional requirements with unique identifiers, priority ratings, and verification methods."
    )

    rwh.add_table_caption("3.1", "Comprehensive Functional Requirements Specification (FR-01 to FR-10)")
    tbl_fr = doc.add_table(rows=11, cols=4)
    headers_fr = ["Req ID", "Requirement Description", "Priority", "Verification Method"]
    widths_fr = [0.8, 3.4, 0.9, 1.2]
    data_fr = [
        ["FR-01", "The system shall ingest user-uploaded night sky images in PNG, JPG, JPEG, and WEBP formats up to 15 MB in size.", "Critical", "MIME Validation Test"],
        ["FR-02", "The system shall automatically resize ingested images to a maximum dimension of 1200 px while strictly preserving aspect ratio.", "High", "Dimension Check Test"],
        ["FR-03", "The system shall convert BGR images to single-channel 8-bit grayscale luminance arrays.", "Critical", "Channel Matrix Test"],
        ["FR-04", "The system shall apply 5x5 Gaussian blur to attenuate high-frequency CMOS sensor noise and hot pixels.", "High", "Kernel Inspection"],
        ["FR-05", "The system shall apply CLAHE and Morphological Top-Hat opening to isolate bright stellar peaks from light pollution haze.", "Critical", "Histogram Variance Test"],
        ["FR-06", "The system shall extract sub-pixel star spatial centroids (cX, cY) using OpenCV image moments (M00, M10, M01).", "Critical", "Centroid Precision Test"],
        ["FR-07", "The system shall normalize extracted coordinates to zero-mean, unit-variance [0, 1] relative point sets.", "Critical", "Normalization Bounds"],
        ["FR-08", "The system shall match normalized star centroids against SQLite constellation templates across 12 discrete rotation angles.", "Critical", "Procrustes Fit Score"],
        ["FR-09", "The system shall render an annotated overlay image depicting cyan centroid circles, golden asterism lines, and diagnostic banners.", "High", "Visual Inspection"],
        ["FR-10", "The system shall generate a downloadable, publication-grade ReportLab PDF celestial analysis report.", "High", "PDF Structure Test"]
    ]
    rwh.format_table(tbl_fr, widths_fr, headers_fr, data_fr)

    rwh.add_heading2("3.3 Non-Functional Requirements Specification")
    rwh.add_body_p(
        "Non-functional requirements specify the operational quality attributes, performance constraints, and architectural standards enforced by StarMap AI. "
        "Table 3.2 details these engineering constraints."
    )

    rwh.add_table_caption("3.2", "Non-Functional Requirements Specification (NFR-01 to NFR-08)")
    tbl_nfr = doc.add_table(rows=9, cols=4)
    headers_nfr = ["NFR ID", "Category", "Quality Constraint Specification", "Target Metric"]
    widths_nfr = [0.9, 1.2, 3.0, 1.2]
    data_nfr = [
        ["NFR-01", "Performance", "End-to-end execution latency for a 2-megapixel image shall not exceed 500 ms on standard dual-core laptop hardware.", "< 500 ms Latency"],
        ["NFR-02", "Usability", "The user interface shall support intuitive drag-and-drop file ingestion and provide dual-mode raw vs. annotated canvas toggling.", "1-Click Interaction"],
        ["NFR-03", "Reliability", "The DIP pipeline shall gracefully handle empty, overexposed, or blurry images without crashing, returning informative user alerts.", "100% Error Catching"],
        ["NFR-04", "Portability", "The application shall execute consistently across Windows 10/11, macOS, and Linux without external proprietary software.", "Multi-OS Support"],
        ["NFR-05", "Extensibility", "The constellation database schema shall permit insertion of new celestial templates via simple JSON coordinate payloads.", "Zero-Downtime Seed"],
        ["NFR-06", "Security", "The backend shall enforce strict file extension checks, sanitize image filenames, and prevent directory traversal exploits.", "Sanitized Uploads"],
        ["NFR-07", "Aesthetics", "The UI shall adhere to modern deep-space glassmorphism with accessible high-contrast dark and light modes.", "WCAG AA Compliance"],
        ["NFR-08", "Maintainability", "All backend DIP services, route handlers, and utility builders shall follow modular, decoupled Python PEP-8 design.", "Clean Architecture"]
    ]
    rwh.format_table(tbl_nfr, widths_nfr, headers_nfr, data_nfr)

    rwh.add_heading2("3.4 Hardware Requirements")
    rwh.add_body_p(
        "StarMap AI is engineered to be exceptionally lightweight, requiring no specialized GPU acceleration for inference. "
        "Table 3.3 summarizes the minimum and recommended hardware specifications."
    )

    rwh.add_table_caption("3.3", "Hardware Specifications for Development and Deployment Tiers")
    tbl_hw = doc.add_table(rows=5, cols=3)
    headers_hw = ["Hardware Component", "Minimum Required Specification", "Recommended Target Specification"]
    widths_hw = [1.8, 2.2, 2.3]
    data_hw = [
        ["Central Processing Unit (CPU)", "Intel Core i3 (4th Gen) / AMD Ryzen 3 (Dual-Core)", "Intel Core i5 / i7 (8th Gen+) / Apple M-Series"],
        ["System Memory (RAM)", "4 GB DDR3/DDR4", "8 GB – 16 GB DDR4/DDR5"],
        ["Storage Space", "500 MB free space (Code & DB)", "2 GB free SSD space (Logs & PDF Archive)"],
        ["Display Resolution", "1280 × 720 HD display", "1920 × 1080 Full HD or higher IPS display"]
    ]
    rwh.format_table(tbl_hw, widths_hw, headers_hw, data_hw)

    rwh.add_heading2("3.5 Software Requirements and Environment")
    rwh.add_body_p(
        "The software stack utilizes modern, stable, open-source libraries across both the backend and frontend. Table 3.4 outlines the verified software environment."
    )

    rwh.add_table_caption("3.4", "Software Stack, Framework Versions, and Environment Dependencies")
    tbl_sw = doc.add_table(rows=7, cols=3)
    headers_sw = ["Software Layer", "Technology / Framework Name", "Verified Production Version"]
    widths_sw = [1.8, 2.3, 2.2]
    data_sw = [
        ["Operating System", "Microsoft Windows 11 (64-bit) / Linux Ubuntu 22.04", "OS Build 22631+ / Kernel 5.15+"],
        ["Backend Runtime", "Python (CPython Engine)", "Version 3.12.4"],
        ["Backend REST Framework", "FastAPI (Starlette + Pydantic v2)", "Version 0.115.0+ / Uvicorn 0.30.0+"],
        ["Computer Vision Engine", "OpenCV (opencv-python) + NumPy", "OpenCV 4.10.0+ / NumPy 1.26.0+"],
        ["PDF Generation Engine", "ReportLab Platypus Framework", "Version 4.2.0+"],
        ["Frontend UI Runtime", "Node.js (V8) + React.js + Vite + Tailwind CSS", "Node v26.7.0 / React 19.2 / Vite 8.2"]
    ]
    rwh.format_table(tbl_sw, widths_sw, headers_sw, data_sw)

    rwh.add_heading2("3.6 User Roles and Permissions")
    rwh.add_body_p(
        "StarMap AI defines three primary operational user personas: "
        "(1) Guest / Student User: Can upload night sky photos, execute DIP constellation detection, inspect dual-mode star visualizer canvases, browse the constellation library, and download ReportLab PDF celestial audit reports; "
        "(2) Academic Evaluator / Viva Examiner: Performs stress testing, inspects sub-pixel moment coordinates, reviews test logs, and evaluates algorithmic robustness; and "
        "(3) System Administrator / Developer: Manages the SQLite constellation template catalog, executes database re-seeding scripts, configures CORS proxy routes, and inspects server audit logs."
    )

    rwh.add_heading2("3.7 Detailed Use-Case Descriptions")
    rwh.add_body_p(
        "To rigorously formalize system behavior, Table 3.5 provides the comprehensive use-case specification for the primary system workflow: UC-01 (Detect Constellation)."
    )

    rwh.add_table_caption("3.5", "Detailed Tabular Specification for Primary Use Case UC-01 (Detect Constellation)")
    tbl_uc = doc.add_table(rows=9, cols=2)
    headers_uc = ["Use Case Element", "Detailed System Specification"]
    widths_uc = [1.8, 4.5]
    data_uc = [
        ["Use Case ID & Name", "UC-01: Detect Night Sky Constellation from Photograph"],
        ["Primary Actor", "Student / Amateur Astronomer (Browser Client)"],
        ["Preconditions", "FastAPI backend server is running on port 8000; React frontend is accessible on port 5173."],
        ["Trigger", "User drops or selects an image file and initiates the detection scan."],
        ["Main Success Scenario", "1. User selects night sky photo.\n2. Frontend validates file extension and submits multipart/form-data to /detect-constellation.\n3. Backend downsamples image, applies grayscale, Gaussian blur, and CLAHE Top-Hat filter.\n4. OTSU thresholding isolates binary star mask; spatial moments extract centroids (cX, cY).\n5. Pattern matcher normalizes coordinates and computes Procrustes affine score across templates.\n6. Annotated overlay image is drawn and saved in uploads/ directory.\n7. ReportLab PDF audit report is built and stored in reports/ directory.\n8. HTTP 200 JSON payload returns detected constellation, confidence score, and asset URLs.\n9. Frontend updates StarCanvas and displays ResultCard with PDF download link."],
        ["Alternative Flows", "Alt-1 (Invalid File Type): Client displays error banner 'Invalid image format. Allowed: PNG, JPG, WEBP'.\nAlt-2 (Low Star Count < 3): Backend flags low visibility and returns fallback match with cautionary alert."],
        ["Postconditions", "Detection record inserted into SQLite database; processed overlay and PDF stored on disk."],
        ["Performance Target", "Total round-trip response time under 500 ms on 1080p source photo."]
    ]
    rwh.format_table(tbl_uc, widths_uc, headers_uc, data_uc)

    rwh.add_heading2("3.8 Assumptions, Dependencies, and Technical Constraints")
    rwh.add_body_p(
        "The system architecture operates under the following well-defined assumptions: "
        "(1) The uploaded photograph contains at least three discernible bright stars corresponding to the target constellation; "
        "(2) Handheld camera shots do not exceed extreme motion blur beyond the recovery capability of Gaussian low-pass spatial filtering; "
        "(3) The client device supports HTML5 Canvas and modern ES6 JavaScript; and "
        "(4) The local host allows loopback network traffic between the Vite dev server (port 5173) and the FastAPI backend (port 8000)."
    )

print("Chapters 1 to 3 written successfully.")
