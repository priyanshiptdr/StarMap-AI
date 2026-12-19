import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

ASSETS_DIR = r"c:\Users\priya\OneDrive\Desktop\Projects\StarMap AI\report_assets"

# 1. Activity Diagram
def make_activity_diagram():
    fig, ax = plt.subplots(figsize=(10, 11), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 110)
    ax.axis('off')

    ax.text(50, 106, "StarMap AI — UML Activity Diagram", ha='center', fontsize=13, fontweight='bold', color='#0F172A')

    # Initial node (filled circle)
    ax.add_patch(patches.Circle((50, 100), 2.2, facecolor='#1E293B'))

    # Helper for action states (rounded rectangles)
    def action(x, y, text, color='#EFF6FF', border='#2563EB'):
        box = patches.FancyBboxPatch((x - 22, y - 3.5), 44, 7, boxstyle="round,pad=0.4", facecolor=color, edgecolor=border, lw=1.5)
        ax.add_patch(box)
        ax.text(x, y, text, ha='center', va='center', fontsize=7.5, fontweight='bold', color='#1E293B')

    action(50, 90, "User Selects Night Sky Image File")
    action(50, 80, "Client Validates MIME Type (PNG, JPG, WEBP)")
    action(50, 70, "FastAPI Ingests Image & Passes to OpenCV DIP")
    action(50, 60, "Convert to Grayscale & Apply 5x5 Gaussian Blur")
    action(50, 50, "CLAHE Contrast Expansion & Top-Hat Morphology")
    action(50, 40, "OTSU Thresholding & Extract Centroid Moments (M00, M10, M01)")
    
    # Decision Diamond
    pts = np_diamond = [(50, 33), (58, 29), (50, 25), (42, 29)]
    ax.add_patch(patches.Polygon(pts, closed=True, facecolor='#FEF3C7', edgecolor='#D97706', lw=1.5))
    ax.text(50, 29, "Stars >= 3?", ha='center', va='center', fontsize=7.2, fontweight='bold', color='#B45309')

    action(50, 18, "Normalize Point Set & Match via Procrustes Affine Alignment")
    action(50, 9, "Annotate Overlay, Insert SQLite Record & Build PDF Report")

    # Final Node (Bullseye)
    ax.add_patch(patches.Circle((50, 2), 2.5, facecolor='#FFFFFF', edgecolor='#1E293B', lw=1.5))
    ax.add_patch(patches.Circle((50, 2), 1.5, facecolor='#1E293B'))

    # Low star fallback action
    action(82, 29, "Log Fallback Flag &\nSuggest Re-upload", color='#FEE2E2', border='#DC2626')

    # Connecting arrows
    def connect(y1, y2):
        ax.annotate("", xy=(50, y2), xytext=(50, y1), arrowprops=dict(arrowstyle="->", color="#334155", lw=1.4))

    connect(97.8, 93.8)
    connect(86.2, 83.8)
    connect(76.2, 73.8)
    connect(66.2, 63.8)
    connect(56.2, 53.8)
    connect(46.2, 43.8)
    connect(36.2, 33.2)

    # Decision arrows
    ax.annotate("", xy=(50, 21.8), xytext=(50, 24.8), arrowprops=dict(arrowstyle="->", color="#059669", lw=1.4))
    ax.text(46, 23.5, "[Yes]", fontsize=7, color="#059669", fontweight='bold')

    ax.annotate("", xy=(60, 29), xytext=(58.2, 29), arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.4))
    ax.text(64, 30.5, "[No]", fontsize=7, color="#DC2626", fontweight='bold')

    # Fallback to final
    ax.plot([82, 82, 53], [25.5, 9, 9], color='#DC2626', lw=1.2, linestyle=':')
    
    connect(14.2, 12.8)
    connect(5.2, 4.6)

    plt.tight_layout()
    output_path = os.path.join(ASSETS_DIR, "fig7_activity_diagram.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Generated: {output_path}")

# 2. Wireframe for Library
def make_library_wireframe():
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    b_frame = patches.Rectangle((2, 2), 96, 96, facecolor='#FFFFFF', edgecolor='#334155', lw=2)
    ax.add_patch(b_frame)
    b_bar = patches.Rectangle((2, 90), 96, 8, facecolor='#F1F5F9', edgecolor='#CBD5E1', lw=1)
    ax.add_patch(b_bar)
    for idx, c in enumerate(['#EF4444', '#F59E0B', '#10B981']):
        ax.add_patch(patches.Circle((5 + idx * 3, 94), 1.2, facecolor=c))
    ax.text(50, 94, "https://starmap-ai.local/library — Celestial Constellation Catalog", ha='center', va='center', fontsize=7, color='#64748B')

    # Navbar
    ax.add_patch(patches.Rectangle((4, 82), 92, 7, facecolor='#0F172A', edgecolor='#1E293B'))
    ax.text(8, 85.5, "✨ StarMap AI", fontsize=8.5, fontweight='bold', color='#FFFFFF', va='center')
    ax.text(70, 85.5, "Home   Detect   [Library]   🌙/☀️", fontsize=7.5, color='#CBD5E1', va='center')

    ax.text(6, 75, "Celestial Constellation Reference Catalog", fontsize=11, fontweight='bold', color='#0F172A')
    ax.text(6, 70, "Explore reference template star geometries, brightest alpha stars, and optimal viewing seasons stored in SQLite.", fontsize=7, color='#64748B')

    # 3 Constellation Cards
    cards = [
        ("ORION (The Hunter)", "Rigel / Betelgeuse", "Winter (Dec - Feb)", "Famous for 3-star Belt. Contains 7 template stars.", 6),
        ("URSA MAJOR (Great Bear)", "Alioth", "Spring (Apr - Jun)", "Features Big Dipper pointer stars towards Polaris.", 37),
        ("CASSIOPEIA (The Queen)", "Shedar", "Autumn (Oct - Dec)", "Forms iconic 'W' / 'M' shape across northern sky.", 68)
    ]
    for title, star, season, desc, cx in cards:
        ax.add_patch(patches.FancyBboxPatch((cx, 16), 26, 48, boxstyle="round,pad=0.5", facecolor='#F8FAFC', edgecolor='#CBD5E1'))
        # Card image area
        ax.add_patch(patches.Rectangle((cx + 1, 38), 24, 23, facecolor='#0B1329'))
        ax.text(cx + 13, 49.5, "[ Star Pattern Skeleton ]", ha='center', fontsize=6.5, color='#38BDF8')
        ax.text(cx + 2, 33, title, fontsize=7.5, fontweight='bold', color='#0F172A')
        ax.text(cx + 2, 28, f"Alpha: {star}", fontsize=6.5, color='#2563EB')
        ax.text(cx + 2, 24, f"Season: {season}", fontsize=6.5, color='#059669')
        ax.text(cx + 2, 19, desc, fontsize=6.2, color='#64748B')

    plt.tight_layout()
    output_path = os.path.join(ASSETS_DIR, "fig15_wireframe_library.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Generated: {output_path}")

make_activity_diagram()
make_library_wireframe()
