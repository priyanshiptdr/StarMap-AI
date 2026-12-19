import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ASSETS_DIR = r"c:\Users\priya\OneDrive\Desktop\Projects\StarMap AI\report_assets"
os.makedirs(ASSETS_DIR, exist_ok=True)

plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'

# -------------------------------------------------------------
# 1. System Architecture Diagram
# -------------------------------------------------------------
def make_architecture_diagram():
    fig, ax = plt.subplots(figsize=(12, 7.5), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    # Background canvas card
    bg = patches.FancyBboxPatch((1, 1), 98, 98, boxstyle="round,pad=1", facecolor='#F8FAFC', edgecolor='#CBD5E1', lw=1.5)
    ax.add_patch(bg)

    # Title
    ax.text(50, 95, "StarMap AI — System Architecture & Layered Component Model", 
            ha='center', va='center', fontsize=15, fontweight='bold', color='#0F172A')
    ax.text(50, 91.5, "Client-Side SPA | API Gateway & Proxy | Asynchronous REST Backend | OpenCV DIP Engine | SQLite Persistence", 
            ha='center', va='center', fontsize=9.5, color='#64748B')

    # Layer 1: Client Tier
    client_box = patches.FancyBboxPatch((4, 60), 26, 26, boxstyle="round,pad=0.8", facecolor='#EFF6FF', edgecolor='#3B82F6', lw=2)
    ax.add_patch(client_box)
    ax.text(17, 82.5, "PRESENTATION LAYER\n(React 19 + Vite + Tailwind CSS)", ha='center', va='center', fontsize=10.5, fontweight='bold', color='#1E40AF')
    
    components_client = [
        "• Modern Dark/Light Theme Provider",
        "• Interactive Dual StarCanvas",
        "• Drag-and-Drop Image Uploader",
        "• Real-time Confidence Meter Card",
        "• Celestial Constellation Library",
        "• Scan History & Audit Viewer"
    ]
    for idx, c in enumerate(components_client):
        ax.text(6, 77 - idx * 2.8, c, fontsize=8, color='#1E293B')

    # Layer 2: API Gateway & Proxy
    proxy_box = patches.FancyBboxPatch((35, 63), 16, 20, boxstyle="round,pad=0.8", facecolor='#F5F3FF', edgecolor='#8B5CF6', lw=2)
    ax.add_patch(proxy_box)
    ax.text(43, 79.5, "API GATEWAY\n(Vite Reverse Proxy)", ha='center', va='center', fontsize=10, fontweight='bold', color='#5B21B6')
    proxy_items = [
        "• Port 5173 -> 8000",
        "• CORS Management",
        "• /detect-constellation",
        "• /upload-image",
        "• /download-report",
        "• /static uploads/reports"
    ]
    for idx, c in enumerate(proxy_items):
        ax.text(36.5, 74.5 - idx * 2.6, c, fontsize=7.5, color='#334155')

    # Layer 3: Application Server (FastAPI)
    backend_box = patches.FancyBboxPatch((56, 48), 40, 38, boxstyle="round,pad=0.8", facecolor='#F0FDF4', edgecolor='#10B981', lw=2)
    ax.add_patch(backend_box)
    ax.text(76, 82.5, "APPLICATION LOGIC LAYER (FastAPI Backend)", ha='center', va='center', fontsize=11, fontweight='bold', color='#065F46')

    # Sub-boxes in backend
    # DIP Box
    dip_box = patches.FancyBboxPatch((58, 51), 17, 26, boxstyle="round,pad=0.5", facecolor='#FFFFFF', edgecolor='#059669', lw=1.5)
    ax.add_patch(dip_box)
    ax.text(66.5, 74, "OpenCV DIP Pipeline", ha='center', va='center', fontsize=9, fontweight='bold', color='#047857')
    dip_items = [
        "1. Image Ingestion (CV2)",
        "2. Grayscale Conversion",
        "3. Gaussian Noise Filtering",
        "4. CLAHE + Top-Hat Filter",
        "5. OTSU Binarization",
        "6. Spatial Moments (M00, M10, M01)",
        "7. Sub-pixel Centroids"
    ]
    for idx, c in enumerate(dip_items):
        ax.text(59, 70 - idx * 2.6, c, fontsize=7.2, color='#1F2937')

    # Matching & PDF Box
    match_box = patches.FancyBboxPatch((77, 51), 17, 26, boxstyle="round,pad=0.5", facecolor='#FFFFFF', edgecolor='#0D9488', lw=1.5)
    ax.add_patch(match_box)
    ax.text(85.5, 74, "Pattern & PDF Engine", ha='center', va='center', fontsize=9, fontweight='bold', color='#0F766E')
    match_items = [
        "• Centroid Normalization",
        "• Rotational Alignment",
        "• Procrustes Distance",
        "• Constellation Classifier",
        "• Star Skeleton Renderer",
        "• Cyan/Gold Overlay",
        "• ReportLab PDF Builder"
    ]
    for idx, c in enumerate(match_items):
        ax.text(78, 70 - idx * 2.6, c, fontsize=7.2, color='#1F2937')

    # Layer 4: Data & File Storage Tier
    storage_box = patches.FancyBboxPatch((15, 6), 70, 32, boxstyle="round,pad=0.8", facecolor='#FFFBEB', edgecolor='#F59E0B', lw=2)
    ax.add_patch(storage_box)
    ax.text(50, 34, "DATA PERSISTENCE & FILE STORAGE LAYER", ha='center', va='center', fontsize=11, fontweight='bold', color='#92400E')

    # SQLite Sub-box
    db_box = patches.FancyBboxPatch((18, 9), 30, 21, boxstyle="round,pad=0.5", facecolor='#FFFFFF', edgecolor='#D97706', lw=1.5)
    ax.add_patch(db_box)
    ax.text(33, 27, "SQLite Database (starmap.db)", ha='center', va='center', fontsize=9.5, fontweight='bold', color='#B45309')
    db_items = [
        "• Table 'constellations': catalog templates",
        "• Table 'uploads': ingested image logs",
        "• Table 'detections': centroids, scores, audit"
    ]
    for idx, c in enumerate(db_items):
        ax.text(19.5, 22.5 - idx * 4.2, c, fontsize=7.5, color='#374151')

    # File System Sub-box
    fs_box = patches.FancyBboxPatch((52, 9), 30, 21, boxstyle="round,pad=0.5", facecolor='#FFFFFF', edgecolor='#D97706', lw=1.5)
    ax.add_patch(fs_box)
    ax.text(67, 27, "Local Media & Reports Storage", ha='center', va='center', fontsize=9.5, fontweight='bold', color='#B45309')
    fs_items = [
        "• uploads/ : Raw night sky images",
        "• uploads/ : Processed overlay annotations",
        "• reports/ : Downloadable ReportLab PDFs"
    ]
    for idx, c in enumerate(fs_items):
        ax.text(53.5, 22.5 - idx * 4.2, c, fontsize=7.5, color='#374151')

    # Connecting Arrows
    # Client to Proxy
    ax.annotate("", xy=(34.5, 73), xytext=(30.5, 73),
                arrowprops=dict(arrowstyle="<->", color="#2563EB", lw=2))
    ax.text(32.5, 74.5, "HTTP/JSON", ha='center', fontsize=7, color="#1E40AF", fontweight='bold')

    # Proxy to Backend
    ax.annotate("", xy=(55.5, 73), xytext=(51.5, 73),
                arrowprops=dict(arrowstyle="<->", color="#7C3AED", lw=2))
    ax.text(53.5, 74.5, "Forward", ha='center', fontsize=7, color="#6D28D9", fontweight='bold')

    # Backend to Database
    ax.annotate("", xy=(33, 30.5), xytext=(65, 47.5),
                arrowprops=dict(arrowstyle="<->", color="#059669", lw=2))
    ax.text(46, 41, "SQL Queries & Logs", fontsize=7.5, color="#065F46", fontweight='bold')

    # Backend to Files
    ax.annotate("", xy=(67, 30.5), xytext=(80, 47.5),
                arrowprops=dict(arrowstyle="<->", color="#059669", lw=2))
    ax.text(76, 41, "Read/Write Assets", fontsize=7.5, color="#065F46", fontweight='bold')

    plt.tight_layout()
    output_path = os.path.join(ASSETS_DIR, "fig1_system_architecture.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Generated: {output_path}")

# -------------------------------------------------------------
# 2. System Flowchart
# -------------------------------------------------------------
def make_flowchart():
    fig, ax = plt.subplots(figsize=(10, 13), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 130)
    ax.axis('off')

    ax.text(50, 126, "StarMap AI — Comprehensive System Flowchart", ha='center', va='center', fontsize=14, fontweight='bold', color='#0F172A')

    # Helper function for flowchart nodes
    def draw_node(shape, x, y, w, h, text, color, border):
        if shape == 'oval':
            patch = patches.FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.5", facecolor=color, edgecolor=border, lw=1.8)
        elif shape == 'rect':
            patch = patches.Rectangle((x - w/2, y - h/2), w, h, facecolor=color, edgecolor=border, lw=1.8)
        elif shape == 'io':
            # Parallelogram
            pts = np.array([[x - w/2 + 2, y - h/2], [x + w/2, y - h/2], [x + w/2 - 2, y + h/2], [x - w/2, y + h/2]])
            patch = patches.Polygon(pts, closed=True, facecolor=color, edgecolor=border, lw=1.8)
        elif shape == 'diamond':
            pts = np.array([[x, y + h/2], [x + w/2, y], [x, y - h/2], [x - w/2, y]])
            patch = patches.Polygon(pts, closed=True, facecolor=color, edgecolor=border, lw=1.8)
        ax.add_patch(patch)
        ax.text(x, y, text, ha='center', va='center', fontsize=8, fontweight='bold', color='#1E293B', multialignment='center')

    # Steps
    # 1. Start (Oval)
    draw_node('oval', 50, 120, 24, 5.5, "START", '#E0E7FF', '#4338CA')
    
    # 2. Input Image (IO)
    draw_node('io', 50, 110, 36, 6, "User Uploads Night Sky Photograph\n(PNG / JPG / WEBP)", '#EFF6FF', '#2563EB')
    
    # 3. Check file validity (Diamond)
    draw_node('diamond', 50, 98, 30, 9, "Valid Image\nFormat?", '#FEF3C7', '#D97706')

    # Error path
    draw_node('rect', 85, 98, 20, 6, "Display Format\nError Alert", '#FEE2E2', '#DC2626')
    draw_node('oval', 85, 87, 18, 5, "TERMINATE", '#FEE2E2', '#DC2626')

    # 4. Preprocessing (Rect)
    draw_node('rect', 50, 84, 46, 7.5, "Digital Image Preprocessing:\n1. BGR to Grayscale | 2. 5x5 Gaussian Blur\n3. CLAHE Contrast & Top-Hat Morphology", '#F0FDF4', '#059669')

    # 5. Thresholding & Contours (Rect)
    draw_node('rect', 50, 71, 46, 7.5, "Star Candidate Segmentation:\n1. OTSU + Adaptive Binarization\n2. 3x3 Elliptic Morphological Opening\n3. External Contour Boundary Tracing", '#F0FDF4', '#059669')

    # 6. Centroid Calculation (Rect)
    draw_node('rect', 50, 58, 46, 7.5, "Sub-Pixel Centroid Extraction:\nImage Moments: M00, M10, M01\nCentroids: x̄ = M10/M00, ȳ = M01/M00\nCoordinate Normalization to [0, 1]", '#F0FDF4', '#059669')

    # 7. Check star count (Diamond)
    draw_node('diamond', 50, 45, 30, 9, "Stars Found\n>= 3?", '#FEF3C7', '#D97706')

    # Star count low path
    draw_node('rect', 85, 45, 22, 6, "Flag Low-Visibility\nFallback Match", '#FEF9C3', '#CA8A04')

    # 8. Pattern Matching (Rect)
    draw_node('rect', 50, 32, 46, 7.5, "Geometric Shape Matching Engine:\n1. Query SQLite Constellation Catalog\n2. Rigid 2D Rotational Alignment (12 steps)\n3. Procrustes Distance & Best Fit Score", '#ECFDF5', '#10B981')

    # 9. Output Annotation & PDF (Rect)
    draw_node('rect', 50, 19, 46, 7.5, "Visual Overlay & Report Generation:\n1. Cyan Centroid Rings & Gold Asterism Lines\n2. Insert Scan Record into SQLite DB\n3. Build ReportLab PDF Celestial Audit", '#EFF6FF', '#3B82F6')

    # 10. Display to User (IO)
    draw_node('io', 50, 8, 42, 6, "Display Dual Interactive StarCanvas,\nConfidence Score & PDF Download Link", '#F5F3FF', '#7C3AED')

    # 11. End (Oval)
    draw_node('oval', 50, 1, 24, 4.5, "END", '#E0E7FF', '#4338CA')

    # Connecting Arrows
    def arrow(x1, y1, x2, y2, label=None, lx=0, ly=0):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="->", color="#334155", lw=1.5))
        if label:
            ax.text(lx, ly, label, fontsize=7.5, fontweight='bold', color="#1E293B", ha='center', va='center')

    arrow(50, 117.2, 50, 113)
    arrow(50, 107, 50, 102.5)
    
    # Diamond 1 arrows
    arrow(50, 93.5, 50, 87.8, "YES", 47, 91)
    arrow(65, 98, 75, 98, "NO", 70, 99.5)
    arrow(85, 95, 85, 89.5)

    # Preprocessing to Segmentation
    arrow(50, 80.2, 50, 74.8)

    # Segmentation to Centroids
    arrow(50, 67.2, 50, 61.8)

    # Centroids to Diamond 2
    arrow(50, 54.2, 50, 49.5)

    # Diamond 2 arrows
    arrow(50, 40.5, 50, 35.8, "YES", 47, 38)
    arrow(65, 45, 74, 45, "NO", 69.5, 46.5)
    # Re-route low star count back to matching
    ax.plot([85, 85, 73], [42, 32, 32], color="#334155", lw=1.5)
    ax.annotate("", xy=(73, 32), xytext=(76, 32),
                arrowprops=dict(arrowstyle="->", color="#334155", lw=1.5))

    # Matching to Output
    arrow(50, 28.2, 50, 22.8)

    # Output to Display
    arrow(50, 15.2, 50, 11)

    # Display to End
    arrow(50, 5, 50, 3.3)

    plt.tight_layout()
    output_path = os.path.join(ASSETS_DIR, "fig2_system_flowchart.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Generated: {output_path}")

# -------------------------------------------------------------
# 3. Data Flow Diagrams (Context Level 0 & Level 1)
# -------------------------------------------------------------
def make_dfd_diagrams():
    # Context Level 0 DFD
    fig, ax = plt.subplots(figsize=(10, 4.5), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 50)
    ax.axis('off')

    ax.text(50, 46, "StarMap AI — Data Flow Diagram (DFD Level 0: Context Level)", ha='center', fontsize=12, fontweight='bold', color='#0F172A')

    # External Entity 1: User / Student
    e1 = patches.Rectangle((5, 15), 18, 18, facecolor='#EFF6FF', edgecolor='#1D4ED8', lw=2)
    ax.add_patch(e1)
    ax.text(14, 24, "External Entity:\nUser / Student\n(Browser Client)", ha='center', va='center', fontsize=9, fontweight='bold', color='#1E40AF')

    # Central Process 0: StarMap AI System
    p0 = patches.Circle((50, 24), 13, facecolor='#F0FDF4', edgecolor='#047857', lw=2)
    ax.add_patch(p0)
    ax.text(50, 25.5, "Process 0.0\nStarMap AI\nCelestial DIP\nEngine", ha='center', va='center', fontsize=9, fontweight='bold', color='#065F46')

    # Data Store / DB
    d1 = patches.FancyBboxPatch((78, 15), 18, 18, boxstyle="round,pad=0.3", facecolor='#FFFBEB', edgecolor='#D97706', lw=2)
    ax.add_patch(d1)
    ax.text(87, 24, "Data Store (D1):\nSQLite DB &\nFile Storage\n(starmap.db)", ha='center', va='center', fontsize=8.5, fontweight='bold', color='#92400E')

    # Flows User <-> Process
    ax.annotate("", xy=(37, 28), xytext=(23, 28), arrowprops=dict(arrowstyle="->", color="#2563EB", lw=1.8))
    ax.text(30, 30.5, "1. Uploads Sky Photo & Config", ha='center', fontsize=7.5, color="#1E40AF", fontweight='bold')

    ax.annotate("", xy=(23, 20), xytext=(37, 20), arrowprops=dict(arrowstyle="->", color="#059669", lw=1.8))
    ax.text(30, 17, "4. Returns Overlay & PDF Report", ha='center', fontsize=7.5, color="#047857", fontweight='bold')

    # Flows Process <-> DB
    ax.annotate("", xy=(78, 28), xytext=(63, 28), arrowprops=dict(arrowstyle="->", color="#D97706", lw=1.8))
    ax.text(70.5, 30.5, "2. Save Detections & PDF", ha='center', fontsize=7.5, color="#B45309", fontweight='bold')

    ax.annotate("", xy=(63, 20), xytext=(78, 20), arrowprops=dict(arrowstyle="->", color="#D97706", lw=1.8))
    ax.text(70.5, 17, "3. Query Constellations Catalog", ha='center', fontsize=7.5, color="#B45309", fontweight='bold')

    plt.tight_layout()
    output_path = os.path.join(ASSETS_DIR, "fig3_dfd_level0.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Generated: {output_path}")

    # Level 1 DFD
    fig, ax = plt.subplots(figsize=(12, 7.5), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    ax.text(50, 96, "StarMap AI — Data Flow Diagram (DFD Level 1: Sub-Processes)", ha='center', fontsize=13, fontweight='bold', color='#0F172A')

    # Entity: User
    u_box = patches.Rectangle((3, 40), 14, 20, facecolor='#EFF6FF', edgecolor='#2563EB', lw=2)
    ax.add_patch(u_box)
    ax.text(10, 50, "User /\nClient", ha='center', va='center', fontsize=9.5, fontweight='bold', color='#1D4ED8')

    # Sub-Processes (Circles)
    sub_procs = [
        (1.0, "1.0 Ingest &\nValidate Image", 30, 78),
        (2.0, "2.0 DIP Filter &\nCentroid Moments", 55, 78),
        (3.0, "3.0 Geometric\nPattern Matcher", 80, 78),
        (4.0, "4.0 Star Skeleton\nVisualizer", 80, 25),
        (5.0, "5.0 ReportLab\nPDF Generator", 45, 25)
    ]
    for num, txt, px, py in sub_procs:
        c = patches.Circle((px, py), 10.5, facecolor='#F0FDF4', edgecolor='#059669', lw=2)
        ax.add_patch(c)
        ax.text(px, py, txt, ha='center', va='center', fontsize=8, fontweight='bold', color='#065F46')

    # Data Stores
    # D1: Uploads File Storage
    d_uploads = patches.Rectangle((28, 48), 16, 8, facecolor='#FFFBEB', edgecolor='#D97706', lw=1.5)
    ax.add_patch(d_uploads)
    ax.text(36, 52, "D1: Uploads Dir", ha='center', va='center', fontsize=8, fontweight='bold', color='#92400E')

    # D2: Constellations Table
    d_const = patches.Rectangle((72, 48), 16, 8, facecolor='#FFFBEB', edgecolor='#D97706', lw=1.5)
    ax.add_patch(d_const)
    ax.text(80, 52, "D2: Constellations", ha='center', va='center', fontsize=8, fontweight='bold', color='#92400E')

    # D3: Detections Table
    d_det = patches.Rectangle((50, 2), 16, 8, facecolor='#FFFBEB', edgecolor='#D97706', lw=1.5)
    ax.add_patch(d_det)
    ax.text(58, 6, "D3: Detections DB", ha='center', va='center', fontsize=8, fontweight='bold', color='#92400E')

    # Connectors
    # User -> 1.0
    ax.annotate("", xy=(20, 78), xytext=(10, 60), arrowprops=dict(arrowstyle="->", color="#2563EB", lw=1.5))
    ax.text(12, 73, "Raw Image", fontsize=7.5, color="#1E40AF", fontweight='bold')

    # 1.0 -> D1
    ax.annotate("", xy=(36, 56), xytext=(32, 68), arrowprops=dict(arrowstyle="->", color="#B45309", lw=1.5))
    # 1.0 -> 2.0
    ax.annotate("", xy=(44.5, 78), xytext=(40.5, 78), arrowprops=dict(arrowstyle="->", color="#059669", lw=1.5))
    ax.text(42.5, 80.5, "Valid Img", fontsize=7.5, color="#065F46", ha='center', fontweight='bold')

    # 2.0 -> 3.0
    ax.annotate("", xy=(69.5, 78), xytext=(65.5, 78), arrowprops=dict(arrowstyle="->", color="#059669", lw=1.5))
    ax.text(67.5, 80.5, "Centroids (x,y)", fontsize=7.5, color="#065F46", ha='center', fontweight='bold')

    # D2 -> 3.0
    ax.annotate("", xy=(80, 67.5), xytext=(80, 56), arrowprops=dict(arrowstyle="->", color="#B45309", lw=1.5))
    ax.text(85, 61, "Templates", fontsize=7.5, color="#92400E", fontweight='bold')

    # 3.0 -> 4.0
    ax.annotate("", xy=(80, 35.5), xytext=(80, 67.5), arrowprops=dict(arrowstyle="->", color="#059669", lw=1.5))
    ax.text(88, 51, "Matched Name\n& Conf Score", fontsize=7.5, color="#065F46", ha='center', fontweight='bold')

    # 4.0 -> 5.0
    ax.annotate("", xy=(55.5, 25), xytext=(69.5, 25), arrowprops=dict(arrowstyle="->", color="#059669", lw=1.5))
    ax.text(62.5, 27.5, "Overlay Img", fontsize=7.5, color="#065F46", ha='center', fontweight='bold')

    # 5.0 -> D3
    ax.annotate("", xy=(54, 10), xytext=(48, 15), arrowprops=dict(arrowstyle="->", color="#B45309", lw=1.5))
    ax.text(54, 14, "Audit Record", fontsize=7.5, color="#92400E", fontweight='bold')

    # 5.0 -> User
    ax.annotate("", xy=(10, 40), xytext=(35, 25), arrowprops=dict(arrowstyle="->", color="#2563EB", lw=1.5))
    ax.text(18, 30, "Report & Result Data", fontsize=7.5, color="#1E40AF", fontweight='bold')

    plt.tight_layout()
    output_path = os.path.join(ASSETS_DIR, "fig4_dfd_level1.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Generated: {output_path}")

# -------------------------------------------------------------
# 4. UML Use-Case Diagram
# -------------------------------------------------------------
def make_usecase_diagram():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    ax.text(50, 96, "StarMap AI — UML Use-Case Diagram", ha='center', fontsize=14, fontweight='bold', color='#0F172A')

    # System boundary box
    sys_box = patches.Rectangle((28, 5), 68, 87, facecolor='#F8FAFC', edgecolor='#64748B', lw=1.8, linestyle='--')
    ax.add_patch(sys_box)
    ax.text(62, 89, "StarMap AI Application Boundary", ha='center', fontsize=11, fontweight='bold', color='#334155')

    # Actor: Student / Astronomer
    # Stick figure drawing
    ax.add_patch(patches.Circle((14, 60), 3.5, facecolor='#EFF6FF', edgecolor='#1D4ED8', lw=2)) # Head
    ax.plot([14, 14], [56.5, 42], color='#1D4ED8', lw=2) # Torso
    ax.plot([14, 7], [52, 45], color='#1D4ED8', lw=2) # Left arm
    ax.plot([14, 21], [52, 45], color='#1D4ED8', lw=2) # Right arm
    ax.plot([14, 7], [42, 28], color='#1D4ED8', lw=2) # Left leg
    ax.plot([14, 21], [42, 28], color='#1D4ED8', lw=2) # Right leg
    ax.text(14, 23, "Student /\nAstronomer\n(User)", ha='center', fontsize=9.5, fontweight='bold', color='#1E40AF')

    # Use Cases (Ellipses)
    cases = [
        ("UC-01: Upload Night Sky Image", 46, 78),
        ("UC-02: Run OpenCV DIP Centroid Extraction", 78, 78),
        ("UC-03: Match Constellation Pattern", 78, 62),
        ("UC-04: View Dual Star Canvas Overlay", 48, 52),
        ("UC-05: Browse Constellation Library", 48, 38),
        ("UC-06: View Historical Audit Logs", 48, 24),
        ("UC-07: Download ReportLab PDF Report", 78, 16)
    ]

    for label, cx, cy in cases:
        ellipse = patches.Ellipse((cx, cy), 28, 9, facecolor='#EFF6FF', edgecolor='#2563EB', lw=1.5)
        ax.add_patch(ellipse)
        ax.text(cx, cy, label, ha='center', va='center', fontsize=7.5, fontweight='bold', color='#1E293B')

    # Associations (Actor -> Use cases)
    for target_y in [78, 52, 38, 24]:
        ax.plot([21, 32], [50, target_y], color='#334155', lw=1.5)

    # <<include>> and <<extend>> relationships
    # UC-01 <<include>> UC-02
    ax.annotate("", xy=(64, 78), xytext=(60, 78), arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.5, linestyle=':'))
    ax.text(62, 81, "<<include>>", ha='center', fontsize=7, color="#DC2626", fontweight='bold')

    # UC-02 <<include>> UC-03
    ax.annotate("", xy=(78, 67), xytext=(78, 73), arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.5, linestyle=':'))
    ax.text(84, 70, "<<include>>", ha='center', fontsize=7, color="#DC2626", fontweight='bold')

    # UC-04 <<extend>> UC-07
    ax.annotate("", xy=(70, 20), xytext=(58, 48), arrowprops=dict(arrowstyle="->", color="#7C3AED", lw=1.5, linestyle=':'))
    ax.text(68, 35, "<<extend>>", ha='center', fontsize=7, color="#7C3AED", fontweight='bold')

    plt.tight_layout()
    output_path = os.path.join(ASSETS_DIR, "fig5_use_case_diagram.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Generated: {output_path}")

# -------------------------------------------------------------
# 5. UML Sequence Diagram
# -------------------------------------------------------------
def make_sequence_diagram():
    fig, ax = plt.subplots(figsize=(12, 8), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    ax.text(50, 97, "StarMap AI — UML Sequence Diagram (Constellation Detection Flow)", ha='center', fontsize=13, fontweight='bold', color='#0F172A')

    # Lifeline Participants
    lifelines = [
        ("User", 10),
        ("React Client\n(Frontend)", 28),
        ("FastAPI Server\n(API Router)", 48),
        ("OpenCV DIP &\nPattern Engine", 68),
        ("SQLite DB &\nPDF Builder", 88)
    ]

    for label, x in lifelines:
        # Header box
        h_box = patches.FancyBboxPatch((x - 8, 86), 16, 7, boxstyle="round,pad=0.3", facecolor='#EFF6FF', edgecolor='#2563EB', lw=1.5)
        ax.add_patch(h_box)
        ax.text(x, 89.5, label, ha='center', va='center', fontsize=8, fontweight='bold', color='#1E40AF')
        # Dashed lifeline
        ax.plot([x, x], [86, 6], color='#94A3B8', linestyle='--', lw=1.2)

    # Sequence Messages
    messages = [
        (10, 28, 80, "1. Selects image & clicks 'Detect'", "#1E293B", "->"),
        (28, 48, 73, "2. POST /detect-constellation (FormData)", "#2563EB", "->"),
        (48, 68, 66, "3. invoke process_night_sky_image(bytes)", "#059669", "->"),
        (68, 68, 59, "4. Self-call: Grayscale -> Blur -> CLAHE -> Moments", "#0F766E", "self"),
        (68, 88, 52, "5. SELECT * FROM constellations catalog", "#D97706", "->"),
        (88, 68, 46, "6. Return template coordinates [0, 1]", "#D97706", "<--"),
        (68, 68, 40, "7. Self-call: Compute Procrustes similarity & draw overlay", "#0F766E", "self"),
        (68, 88, 33, "8. INSERT INTO detections log & create PDF", "#D97706", "->"),
        (88, 48, 26, "9. Return detection_id, scores, overlay path", "#059669", "<--"),
        (48, 28, 19, "10. HTTP 200 OK JSON (centroids, score, URLs)", "#2563EB", "<--"),
        (28, 10, 12, "11. Render Canvas Overlay, Confidence, & PDF Button", "#1E293B", "<--")
    ]

    for x1, x2, y, text, col, style in messages:
        if style == "self":
            # Self-call arrow
            ax.plot([x1, x1 + 5, x1 + 5, x1], [y + 2, y + 2, y - 2, y - 2], color=col, lw=1.4)
            ax.annotate("", xy=(x1, y - 2), xytext=(x1 + 1, y - 2), arrowprops=dict(arrowstyle="->", color=col, lw=1.4))
            ax.text(x1 + 6, y, text, fontsize=7.5, color=col, fontweight='bold', va='center')
        elif style == "->":
            ax.annotate("", xy=(x2, y), xytext=(x1, y), arrowprops=dict(arrowstyle="->", color=col, lw=1.5))
            ax.text((x1 + x2)/2, y + 1.8, text, fontsize=7.5, color=col, fontweight='bold', ha='center')
        elif style == "<--":
            ax.annotate("", xy=(x2, y), xytext=(x1, y), arrowprops=dict(arrowstyle="->", color=col, lw=1.5, linestyle='--'))
            ax.text((x1 + x2)/2, y + 1.8, text, fontsize=7.5, color=col, fontweight='bold', ha='center')

    plt.tight_layout()
    output_path = os.path.join(ASSETS_DIR, "fig6_sequence_diagram.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Generated: {output_path}")

# -------------------------------------------------------------
# 6. UML Class Diagram
# -------------------------------------------------------------
def make_class_diagram():
    fig, ax = plt.subplots(figsize=(12, 7.5), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    ax.text(50, 96, "StarMap AI — UML Class & Structural Component Diagram", ha='center', fontsize=13, fontweight='bold', color='#0F172A')

    # Helper for UML Class Box
    def draw_class(x, y, w, h, name, attrs, methods, color='#EFF6FF', border='#2563EB'):
        box = patches.Rectangle((x, y), w, h, facecolor=color, edgecolor=border, lw=1.8)
        ax.add_patch(box)
        # Title header
        ax.text(x + w/2, y + h - 3, name, ha='center', fontsize=8.5, fontweight='bold', color='#1E3A8A')
        ax.plot([x, x + w], [y + h - 5, y + h - 5], color=border, lw=1)
        # Attrs
        for idx, a in enumerate(attrs):
            ax.text(x + 1, y + h - 8 - idx * 2.8, a, fontsize=7, color='#1F2937')
        sep_y = y + h - 8 - len(attrs) * 2.8
        ax.plot([x, x + w], [sep_y, sep_y], color=border, lw=1)
        # Methods
        for idx, m in enumerate(methods):
            ax.text(x + 1, sep_y - 3 - idx * 2.8, m, fontsize=7, color='#1F2937')

    # Class 1: ImageProcessor
    draw_class(4, 52, 28, 38, "<<Service>>\nImageProcessor", 
               ["- raw_img: ndarray", "- gray_img: ndarray", "- binary_mask: ndarray"],
               ["+ read_image(path): ndarray", "+ resize_image(img, max_dim)", "+ convert_to_grayscale(img)", "+ apply_gaussian_blur(gray)", "+ enhance_contrast(gray)", "+ apply_thresholding(enhanced)", "+ detect_stars(mask, gray)"])

    # Class 2: PatternMatcher
    draw_class(36, 52, 28, 38, "<<Service>>\nPatternMatcher",
               ["- detected_stars: List[Dict]", "- catalog_templates: List[Dict]"],
               ["+ normalize_point_set(pts)", "+ compute_pattern_similarity()", "+ match_constellation_from_db()", "+ calculate_procrustes_error()"])

    # Class 3: ReportBuilder
    draw_class(68, 52, 28, 38, "<<Utility>>\nPDFReportBuilder",
               ["- reports_dir: Path", "- doc: SimpleDocTemplate", "- styles: StyleSheet"],
               ["+ build_pdf_report(det_data): str", "+ render_header_table()", "+ attach_annotated_image()", "+ render_astronomical_lore()"])

    # Class 4: DatabaseConnection
    draw_class(20, 8, 28, 34, "<<Database>>\nDBConnection",
               ["- DB_PATH: Path", "- conn: sqlite3.Connection"],
               ["+ get_db_connection(): Connection", "+ init_db(): void", "+ seed_constellation_catalog()"])

    # Class 5: DetectionRecord
    draw_class(54, 8, 30, 34, "<<Entity>>\nDetectionRecord",
               ["+ id: int", "+ file_id: str", "+ constellation_name: str", "+ confidence_score: float", "+ stars_detected_count: int", "+ processed_image_path: str"],
               ["+ to_dict(): dict", "+ get_download_url(): str"])

    # Relationship connectors
    # ImageProcessor -> PatternMatcher
    ax.annotate("", xy=(36, 71), xytext=(32, 71), arrowprops=dict(arrowstyle="->", color="#334155", lw=1.5))
    ax.text(34, 73, "provides stars", fontsize=7, ha='center', color='#334155')

    # PatternMatcher -> ReportBuilder
    ax.annotate("", xy=(68, 71), xytext=(64, 71), arrowprops=dict(arrowstyle="->", color="#334155", lw=1.5))
    ax.text(66, 73, "forwards match", fontsize=7, ha='center', color='#334155')

    # DBConnection -> DetectionRecord
    ax.annotate("", xy=(54, 25), xytext=(48, 25), arrowprops=dict(arrowstyle="->", color="#334155", lw=1.5))
    ax.text(51, 27, "persists", fontsize=7, ha='center', color='#334155')

    # PatternMatcher -> DBConnection
    ax.annotate("", xy=(34, 42), xytext=(45, 52), arrowprops=dict(arrowstyle="->", color="#334155", lw=1.5))
    ax.text(37, 48, "queries catalog", fontsize=7, color='#334155')

    plt.tight_layout()
    output_path = os.path.join(ASSETS_DIR, "fig8_class_diagram.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Generated: {output_path}")

# -------------------------------------------------------------
# 7. Database Entity-Relationship (ER) Diagram
# -------------------------------------------------------------
def make_er_diagram():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    ax.text(50, 96, "StarMap AI — Relational Database Entity-Relationship (ER) Schema", ha='center', fontsize=13, fontweight='bold', color='#0F172A')

    def draw_entity(x, y, w, h, title, fields):
        # Header
        h_box = patches.Rectangle((x, y + h - 8), w, 8, facecolor='#1E40AF', edgecolor='#1E3A8A', lw=1.5)
        ax.add_patch(h_box)
        ax.text(x + w/2, y + h - 4, title, ha='center', va='center', fontsize=9, fontweight='bold', color='#FFFFFF')
        # Body
        b_box = patches.Rectangle((x, y), w, h - 8, facecolor='#F8FAFC', edgecolor='#1E3A8A', lw=1.5)
        ax.add_patch(b_box)
        for idx, (is_pk, name, ftype) in enumerate(fields):
            pk_text = "[PK] " if is_pk == 'PK' else ("[FK] " if is_pk == 'FK' else "     ")
            col = '#DC2626' if is_pk == 'PK' else ('#2563EB' if is_pk == 'FK' else '#1E293B')
            ax.text(x + 2, y + h - 13 - idx * 4.2, f"{pk_text}{name}", fontsize=7.5, fontweight='bold', color=col)
            ax.text(x + w - 2, y + h - 13 - idx * 4.2, ftype, fontsize=7.2, color='#64748B', ha='right')

    # Entity 1: Constellations
    const_fields = [
        ('PK', 'id', 'INTEGER'),
        ('', 'name', 'TEXT UNIQUE'),
        ('', 'description', 'TEXT'),
        ('', 'brightest_star', 'TEXT'),
        ('', 'best_viewing_season', 'TEXT'),
        ('', 'pattern_template', 'JSON / TEXT')
    ]
    draw_entity(6, 45, 26, 40, "CONSTELLATIONS", const_fields)

    # Entity 2: Uploads
    upload_fields = [
        ('PK', 'id', 'INTEGER'),
        ('', 'file_id', 'TEXT UNIQUE'),
        ('', 'filename', 'TEXT'),
        ('', 'filepath', 'TEXT'),
        ('', 'file_size', 'INTEGER'),
        ('', 'uploaded_at', 'TIMESTAMP')
    ]
    draw_entity(68, 45, 26, 40, "UPLOADS", upload_fields)

    # Entity 3: Detections (Child table)
    det_fields = [
        ('PK', 'id', 'INTEGER'),
        ('FK', 'file_id', 'TEXT'),
        ('FK', 'constellation_id', 'INTEGER'),
        ('', 'filename', 'TEXT'),
        ('', 'constellation_name', 'TEXT'),
        ('', 'confidence_score', 'REAL'),
        ('', 'stars_detected_count', 'INTEGER'),
        ('', 'processed_image_path', 'TEXT'),
        ('', 'pdf_report_path', 'TEXT'),
        ('', 'created_at', 'TIMESTAMP')
    ]
    draw_entity(34, 4, 32, 54, "DETECTIONS (Audit Log)", det_fields)

    # Relationships
    # Constellations (1) to Detections (N)
    ax.annotate("", xy=(34, 38), xytext=(20, 45), arrowprops=dict(arrowstyle="->", color="#1E40AF", lw=1.8))
    ax.text(22, 40, "1 : N\n(classifies)", fontsize=7.5, color='#1E40AF', fontweight='bold')

    # Uploads (1) to Detections (N)
    ax.annotate("", xy=(66, 38), xytext=(80, 45), arrowprops=dict(arrowstyle="->", color="#1E40AF", lw=1.8))
    ax.text(74, 40, "1 : N\n(records)", fontsize=7.5, color='#1E40AF', fontweight='bold')

    plt.tight_layout()
    output_path = os.path.join(ASSETS_DIR, "fig9_er_diagram.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Generated: {output_path}")

# -------------------------------------------------------------
# 8. DIP Mathematical Pipeline Diagram
# -------------------------------------------------------------
def make_dip_pipeline_math():
    fig, ax = plt.subplots(figsize=(12, 6.5), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    ax.text(50, 95, "StarMap AI — Digital Image Processing (DIP) Mathematical Pipeline", ha='center', fontsize=13, fontweight='bold', color='#0F172A')

    stages = [
        ("Stage 1:\nColor Space\nTransform", "Gray(x,y) =\n0.299R + 0.587G\n+ 0.114B", 10, '#EFF6FF', '#2563EB'),
        ("Stage 2:\nGaussian Noise\nSuppression", "G(x,y) =\n1/(2πσ²) * e^[-(x²+y²)/2σ²]\nKernel: 5 × 5", 28, '#F0FDF4', '#059669'),
        ("Stage 3:\nTop-Hat &\nCLAHE Contrast", "TopHat = I - (I ∘ B)\nIsolates bright peaks\nElliptic B: 15 × 15", 46, '#FFFBEB', '#D97706'),
        ("Stage 4:\nOTSU &\nMorphological Open", "Threshold = T_OTSU\nOpen = (Bin ⊖ B) ⊕ B\nRemoves sensor specks", 64, '#FDF2F8', '#DB2777'),
        ("Stage 5:\nSub-Pixel Centroid\nMoments", "x̄ = M₁₀ / M₀₀\nȳ = M₀₁ / M₀₀\nM_pq = ∑∑ xᵖ y^q I(x,y)", 82, '#F5F3FF', '#7C3AED')
    ]

    for title, formula, cx, bgcol, bcol in stages:
        box = patches.FancyBboxPatch((cx - 8, 30), 16, 54, boxstyle="round,pad=0.5", facecolor=bgcol, edgecolor=bcol, lw=2)
        ax.add_patch(box)
        ax.text(cx, 77, title, ha='center', va='center', fontsize=8.5, fontweight='bold', color=bcol)
        ax.plot([cx - 7, cx + 7], [70, 70], color=bcol, lw=1)
        ax.text(cx, 50, formula, ha='center', va='center', fontsize=7.5, color='#1F2937')

    # Arrows between stages
    for ax_start in [18.5, 36.5, 54.5, 72.5]:
        ax.annotate("", xy=(ax_start + 1.2, 57), xytext=(ax_start - 0.5, 57),
                    arrowprops=dict(arrowstyle="->", color="#334155", lw=2))

    # Bottom summary box: Procrustes matching
    p_box = patches.FancyBboxPatch((10, 6), 80, 18, boxstyle="round,pad=0.5", facecolor='#F8FAFC', edgecolor='#64748B', lw=1.5)
    ax.add_patch(p_box)
    ax.text(50, 20, "Geometric Pattern Matching & Procrustes Affine Shape Invariance", ha='center', fontsize=9.5, fontweight='bold', color='#1E293B')
    ax.text(50, 12, "Points normalized to zero-mean and unit variance:  Z = (P - μ) / max(||P - μ||)\nRotated across 12 discrete angular orientations:  P_rot = Z · R(θ)^T  |  Confidence = max(0, 1.0 - (error × 1.6))", 
            ha='center', fontsize=8, color='#475569')

    plt.tight_layout()
    output_path = os.path.join(ASSETS_DIR, "fig10_dip_pipeline_math.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Generated: {output_path}")

# -------------------------------------------------------------
# 9. UI/UX Wireframes
# -------------------------------------------------------------
def make_wireframes():
    # Wireframe 1: Landing Page
    fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    # Browser Frame
    b_frame = patches.Rectangle((2, 2), 96, 96, facecolor='#FFFFFF', edgecolor='#334155', lw=2)
    ax.add_patch(b_frame)
    # Browser bar
    b_bar = patches.Rectangle((2, 90), 96, 8, facecolor='#F1F5F9', edgecolor='#CBD5E1', lw=1)
    ax.add_patch(b_bar)
    for idx, c in enumerate(['#EF4444', '#F59E0B', '#10B981']):
        ax.add_patch(patches.Circle((5 + idx * 3, 94), 1.2, facecolor=c))
    ax.add_patch(patches.Rectangle((18, 91.5), 64, 5, facecolor='#FFFFFF', edgecolor='#CBD5E1', lw=0.8))
    ax.text(50, 94, "https://starmap-ai.local/ — Deep Space Constellation DIP", ha='center', va='center', fontsize=7, color='#64748B')

    # Navbar
    ax.add_patch(patches.Rectangle((4, 82), 92, 7, facecolor='#0F172A', edgecolor='#1E293B'))
    ax.text(8, 85.5, "✨ StarMap AI", fontsize=8.5, fontweight='bold', color='#FFFFFF', va='center')
    ax.text(70, 85.5, "Home   Detect   About   🌙/☀️", fontsize=7.5, color='#CBD5E1', va='center')

    # Hero section
    ax.add_patch(patches.FancyBboxPatch((8, 38), 84, 40, boxstyle="round,pad=0.5", facecolor='#1E293B', edgecolor='#334155'))
    ax.text(50, 68, "Detect Night Sky Constellations with AI & OpenCV", ha='center', fontsize=12, fontweight='bold', color='#38BDF8')
    ax.text(50, 60, "Automatic sub-pixel star centroid extraction via OpenCV Image Moments (M00, M10, M01),\ngeometric shape matching against celestial catalog, and ReportLab PDF celestial audits.", 
            ha='center', fontsize=7.5, color='#94A3B8')

    # CTA Buttons
    ax.add_patch(patches.FancyBboxPatch((28, 44), 20, 8, boxstyle="round,pad=0.3", facecolor='#2563EB', edgecolor='#1D4ED8'))
    ax.text(38, 48, "☁ Upload Night Sky", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#FFFFFF')

    ax.add_patch(patches.FancyBboxPatch((52, 44), 20, 8, boxstyle="round,pad=0.3", facecolor='#334155', edgecolor='#475569'))
    ax.text(62, 48, "📖 Documentation", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#E2E8F0')

    # Feature Cards
    f_cards = [
        ("🌌 OpenCV DIP Pipeline", "Top-Hat filtering & adaptive OTSU thresholding isolates stars from light haze.", 8),
        ("📐 Invariant Matching", "Rigid 2D affine Procrustes metric classifies Orion, Ursa Major, Cassiopeia.", 38),
        ("📄 ReportLab PDF Audit", "Generates downloadable astronomical reports with star map overlays and lore.", 68)
    ]
    for title, desc, cx in f_cards:
        ax.add_patch(patches.FancyBboxPatch((cx, 8), 24, 26, boxstyle="round,pad=0.4", facecolor='#F8FAFC', edgecolor='#CBD5E1'))
        ax.text(cx + 12, 28, title, ha='center', fontsize=7.5, fontweight='bold', color='#0F172A')
        ax.text(cx + 12, 18, desc, ha='center', fontsize=6.5, color='#64748B')

    plt.tight_layout()
    output_path = os.path.join(ASSETS_DIR, "fig11_wireframe_landing.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Generated: {output_path}")

    # Wireframe 2: Constellation Detector Dashboard
    fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    b_frame = patches.Rectangle((2, 2), 96, 96, facecolor='#FFFFFF', edgecolor='#334155', lw=2)
    ax.add_patch(b_frame)
    # Browser bar
    b_bar = patches.Rectangle((2, 90), 96, 8, facecolor='#F1F5F9', edgecolor='#CBD5E1', lw=1)
    ax.add_patch(b_bar)
    for idx, c in enumerate(['#EF4444', '#F59E0B', '#10B981']):
        ax.add_patch(patches.Circle((5 + idx * 3, 94), 1.2, facecolor=c))
    ax.text(50, 94, "https://starmap-ai.local/detect — Interactive Star Detector Canvas", ha='center', va='center', fontsize=7, color='#64748B')

    # Navbar
    ax.add_patch(patches.Rectangle((4, 82), 92, 7, facecolor='#0F172A', edgecolor='#1E293B'))
    ax.text(8, 85.5, "✨ StarMap AI", fontsize=8.5, fontweight='bold', color='#FFFFFF', va='center')
    ax.text(70, 85.5, "Home   [Detect]   About   🌙/☀️", fontsize=7.5, color='#CBD5E1', va='center')

    # Left Column: Uploader
    up_box = patches.FancyBboxPatch((6, 38), 38, 40, boxstyle="round,pad=0.5", facecolor='#F8FAFC', edgecolor='#3B82F6', linestyle='--')
    ax.add_patch(up_box)
    ax.text(25, 66, "📁 Drag & Drop Night Sky Image", ha='center', fontsize=8.5, fontweight='bold', color='#1E40AF')
    ax.text(25, 58, "PNG, JPG, WEBP formats up to 10MB\nOptimized for astrophotography & smartphone night shots", ha='center', fontsize=6.8, color='#64748B')
    ax.add_patch(patches.FancyBboxPatch((15, 44), 20, 7, boxstyle="round,pad=0.3", facecolor='#2563EB', edgecolor='#1D4ED8'))
    ax.text(25, 47.5, "Browse Image Files", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#FFFFFF')

    # Right Column: Dual Star Canvas
    canv_box = patches.FancyBboxPatch((48, 38), 46, 40, boxstyle="round,pad=0.5", facecolor='#090D16', edgecolor='#1E293B')
    ax.add_patch(canv_box)
    ax.text(71, 73, "STAR VISUALIZER CANVAS", ha='center', fontsize=8, fontweight='bold', color='#E2E8F0')
    # Toggle button
    ax.add_patch(patches.Rectangle((56, 64), 30, 5, facecolor='#1E293B', edgecolor='#334155'))
    ax.text(63.5, 66.5, "Raw Sky", ha='center', va='center', fontsize=6.5, color='#94A3B8')
    ax.add_patch(patches.Rectangle((71, 64), 15, 5, facecolor='#0284C7', edgecolor='#0284C7'))
    ax.text(78.5, 66.5, "Annotated Overlay", ha='center', va='center', fontsize=6.5, fontweight='bold', color='#FFFFFF')

    # Simulated star skeleton (Cyan dots + gold lines)
    stars_x = [55, 62, 70, 78, 85, 65, 80]
    stars_y = [56, 50, 48, 50, 56, 42, 42]
    # Gold skeleton lines
    for i in range(len(stars_x)-1):
        ax.plot([stars_x[i], stars_x[i+1]], [stars_y[i], stars_y[i+1]], color='#F59E0B', lw=1.2)
    # Cyan circles
    for sx, sy in zip(stars_x, stars_y):
        ax.add_patch(patches.Circle((sx, sy), 1.5, facecolor='#06B6D4', edgecolor='#FFFFFF', lw=0.8))

    # Bottom Row: ResultCard
    res_box = patches.FancyBboxPatch((6, 6), 88, 28, boxstyle="round,pad=0.5", facecolor='#F8FAFC', edgecolor='#CBD5E1')
    ax.add_patch(res_box)
    ax.text(12, 28, "🛡 StarMap AI Detection Analysis: ORION", fontsize=9.5, fontweight='bold', color='#0F172A')
    ax.text(12, 23, "Extracted 7 bright star centroids in night sky frame. Rigel & Betelgeuse identified.", fontsize=7.5, color='#475569')

    # Confidence Box
    ax.add_patch(patches.Rectangle((62, 11), 30, 18, facecolor='#EFF6FF', edgecolor='#BFDBFE'))
    ax.text(77, 24, "MATCH CONFIDENCE", ha='center', fontsize=6.5, color='#1E40AF', fontweight='bold')
    ax.text(77, 18, "95.2%", ha='center', fontsize=12, fontweight='bold', color='#D97706')
    ax.add_patch(patches.Rectangle((66, 13), 22, 2.5, facecolor='#CBD5E1'))
    ax.add_patch(patches.Rectangle((66, 13), 20.9, 2.5, facecolor='#059669'))

    # Download Button
    ax.add_patch(patches.FancyBboxPatch((12, 11), 34, 7, boxstyle="round,pad=0.3", facecolor='#059669', edgecolor='#047857'))
    ax.text(29, 14.5, "📄 Download ReportLab PDF Celestial Report", ha='center', va='center', fontsize=7, fontweight='bold', color='#FFFFFF')

    plt.tight_layout()
    output_path = os.path.join(ASSETS_DIR, "fig12_wireframe_detector.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Generated: {output_path}")

make_architecture_diagram()
make_flowchart()
make_dfd_diagrams()
make_usecase_diagram()
make_sequence_diagram()
make_class_diagram()
make_er_diagram()
make_dip_pipeline_math()
make_wireframes()
print("All professional diagrams successfully generated in report_assets!")
