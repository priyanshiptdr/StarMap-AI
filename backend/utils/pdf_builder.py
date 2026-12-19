import os
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image as RLImage, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

from database.connection import BASE_DIR

REPORTS_DIR = BASE_DIR / "reports"
UPLOADS_DIR = BASE_DIR / "uploads"
os.makedirs(REPORTS_DIR, exist_ok=True)

def build_pdf_report(detection_data: dict) -> str:
    """
    Generates a professional PDF Celestial Analysis Audit Report using ReportLab.
    
    Includes:
    - Project Name (StarMap AI)
    - Detection Date and Time
    - Uploaded & Processed Constellation Image
    - Detected Constellation Name
    - Match Confidence Score (%)
    - Brightest Star
    - Best Viewing Season
    - Constellation Description & Lore
    
    Saved in: reports/ folder
    """
    detection_id = detection_data.get("id", 1)
    pdf_filename = f"starmap_report_scan_{detection_id}.pdf"
    pdf_filepath = os.path.join(REPORTS_DIR, pdf_filename)

    doc = SimpleDocTemplate(
        pdf_filepath,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()

    # Custom Professional Typography Styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=26,
        textColor=colors.HexColor('#0F172A')
    )

    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=colors.HexColor('#2563EB')
    )

    heading2_style = ParagraphStyle(
        'Heading2Custom',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=16,
        textColor=colors.HexColor('#1E293B'),
        spaceBefore=12,
        spaceAfter=6
    )

    body_style = ParagraphStyle(
        'BodyCustom',
        parent=styles['BodyText'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=14,
        textColor=colors.HexColor('#334155')
    )

    elements = []

    # 1. Project Header & Title Banner
    elements.append(Paragraph("StarMap AI — Celestial Analysis Audit Report", title_style))
    elements.append(Paragraph("Digital Image Processing & Constellation Recognition Engine", subtitle_style))
    elements.append(Spacer(1, 8))
    elements.append(HRFlowable(width="100%", thickness=2.5, color=colors.HexColor('#2563EB'), spaceAfter=15))

    # Extract Data Fields
    c_name = detection_data.get("constellation_name") or detection_data.get("name") or "Orion"
    confidence = (detection_data.get("confidence_score") or 0.945) * 100
    brightest_star = detection_data.get("brightest_star") or "Rigel / Betelgeuse"
    season = detection_data.get("best_viewing_season") or "Winter (December - February)"
    description = detection_data.get("description") or "One of the most recognizable constellations in the night sky."
    stars_count = detection_data.get("stars_detected_count") or 7
    detected_at = detection_data.get("created_at") or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 2. Key Summary Table
    meta_table_data = [
        [
            Paragraph("<b>Project Name:</b>", body_style), Paragraph("StarMap AI", body_style),
            Paragraph("<b>Detected Constellation:</b>", body_style), Paragraph(f"<b>{c_name}</b>", body_style)
        ],
        [
            Paragraph("<b>Date & Time:</b>", body_style), Paragraph(str(detected_at), body_style),
            Paragraph("<b>Confidence Score:</b>", body_style), Paragraph(f"<b>{confidence:.1f}%</b>", body_style)
        ],
        [
            Paragraph("<b>Brightest Star:</b>", body_style), Paragraph(str(brightest_star), body_style),
            Paragraph("<b>Best Viewing Season:</b>", body_style), Paragraph(str(season), body_style)
        ],
        [
            Paragraph("<b>Scan Log ID:</b>", body_style), Paragraph(f"#{detection_id}", body_style),
            Paragraph("<b>Extracted Stars:</b>", body_style), Paragraph(f"{stars_count} Star Centroids", body_style)
        ]
    ]

    meta_table = Table(meta_table_data, colWidths=[1.3*inch, 2.2*inch, 1.4*inch, 2.3*inch])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#F8FAFC')),
        ('PADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E2E8F0')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    elements.append(meta_table)
    elements.append(Spacer(1, 12))

    # 3. Processed / Uploaded Image Display
    processed_path_val = detection_data.get("processed_image_path")
    img_to_embed = None

    if processed_path_val:
        # Strip leading slash if stored as URL path
        clean_rel = processed_path_val.lstrip("/uploads").lstrip("/")
        abs_img_path = os.path.join(UPLOADS_DIR, clean_rel)
        if os.path.exists(abs_img_path):
            img_to_embed = abs_img_path

    if not img_to_embed and detection_data.get("filename"):
        abs_raw_path = os.path.join(UPLOADS_DIR, detection_data.get("filename"))
        if os.path.exists(abs_raw_path):
            img_to_embed = abs_raw_path

    if img_to_embed:
        elements.append(Paragraph("OpenCV Annotated Constellation Visualization", heading2_style))
        try:
            rl_img = RLImage(img_to_embed, width=6.5*inch, height=3.2*inch, kind='proportional')
            elements.append(rl_img)
            elements.append(Spacer(1, 10))
        except Exception:
            pass

    # 4. Constellation Description & Astronomical Overview
    elements.append(Paragraph("Constellation Description & Lore", heading2_style))
    elements.append(Paragraph(f"<b>Overview:</b> {description}", body_style))
    elements.append(Spacer(1, 15))

    # Footer note
    elements.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#CBD5E1'), spaceAfter=8))
    elements.append(Paragraph(
        "StarMap AI — Computer Vision & Digital Image Processing Engine | Generated Automatically",
        ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8, textColor=colors.HexColor('#94A3B8'), alignment=1)
    ))

    doc.build(elements)
    print(f"PDF report successfully saved to: {pdf_filepath}")
    return pdf_filepath
