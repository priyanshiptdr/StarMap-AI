import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from PIL import Image

ASSETS_DIR = r"c:\Users\priya\OneDrive\Desktop\Projects\StarMap AI\report_assets"
os.makedirs(ASSETS_DIR, exist_ok=True)

def generate_pdf_report_preview():
    fig, ax = plt.subplots(figsize=(8.5, 11), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 130)
    ax.axis('off')

    # Page background (White sheet with subtle shadow)
    page = patches.Rectangle((2, 2), 96, 126, facecolor='#FFFFFF', edgecolor='#CBD5E1', lw=1.5)
    ax.add_patch(page)

    # Top Header Banner
    ax.add_patch(patches.Rectangle((4, 115), 92, 11, facecolor='#0F172A'))
    ax.text(8, 122, "StarMap AI — Celestial Analysis Audit Report", fontsize=11, fontweight='bold', color='#FFFFFF')
    ax.text(8, 118, "Digital Image Processing Laboratory | Autonomous Constellation Classifier", fontsize=7.5, color='#38BDF8')

    # Metadata Grid
    ax.add_patch(patches.Rectangle((4, 88), 92, 24, facecolor='#F8FAFC', edgecolor='#E2E8F0', lw=1))
    
    meta_items = [
        ("Detection Audit ID:", "#SCAN-087EFB", 6, 107),
        ("Constellation Identified:", "ORION (The Hunter)", 52, 107),
        ("Match Confidence Score:", "95.2% (Procrustes Fit)", 6, 100),
        ("Stars Extracted (Moments):", "7 Key Centroids", 52, 100),
        ("Brightest Alpha Star:", "Rigel (Beta Orionis)", 6, 93),
        ("Optimal Viewing Season:", "Winter (Dec - Feb)", 52, 93),
    ]

    for label, val, px, py in meta_items:
        ax.text(px, py, label, fontsize=7.5, fontweight='bold', color='#475569')
        ax.text(px + 23, py, val, fontsize=7.5, fontweight='bold', color='#1E40AF')

    # Section Title
    ax.text(6, 83, "1. Annotated Celestial Sky Map & Spatial Moment Overlay", fontsize=8.5, fontweight='bold', color='#0F172A')

    # Embed real processed image inside the PDF preview if available
    proc_img_path = os.path.join(ASSETS_DIR, "fig13_processed_star_overlay.jpg")
    if os.path.exists(proc_img_path):
        img = Image.open(proc_img_path)
        # Create an inset axes for image
        ax_img = fig.add_axes([0.08, 0.28, 0.84, 0.35])
        ax_img.imshow(img)
        ax_img.axis('off')
        # Border around image
        for spine in ax_img.spines.values():
            spine.set_visible(True)
            spine.set_edgecolor('#1E293B')
            spine.set_linewidth(1.5)

    # Section Title 2
    ax.text(6, 30, "2. Astronomical Catalog Metadata & Astrometric Lore", fontsize=8.5, fontweight='bold', color='#0F172A')
    
    lore_text = (
        "Orion is located on the celestial equator and is visible throughout the world. It is recognizable\n"
        "by the distinctive asterism of Orion's Belt: three bright stars (Alnitak, Alnilam, and Mintaka) in a line.\n"
        "Flanking the belt are Betelgeuse (a red supergiant at the top left) and Rigel (a blue supergiant at the bottom right).\n"
        "Extracted coordinates were normalized to unit variance and matched against the SQLite celestial catalog.\n"
        "Centroid coordinates extracted using OpenCV Moments: M00=142.5, M10/M00=432.18, M01/M00=285.92."
    )
    ax.text(6, 21, lore_text, fontsize=7, color='#334155', linespacing=1.4)

    # Footer
    ax.plot([4, 96], [9, 9], color='#CBD5E1', lw=1)
    ax.text(6, 5.5, "ITM (SLS) Baroda University | Dept. of B.Tech CSE (AI&DS) | Prepared By: Priyanshi Patidar", fontsize=6.5, color='#64748B')
    ax.text(94, 5.5, "Page 1 of 1", fontsize=6.5, color='#64748B', ha='right')

    output_path = os.path.join(ASSETS_DIR, "fig14_report_preview.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Generated PDF Preview: {output_path}")

generate_pdf_report_preview()
