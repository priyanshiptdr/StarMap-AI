import os
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

from app.core.config import UPLOADS_DIR, REPORTS_DIR

def generate_constellation_pdf(detection_record: dict) -> str:
    """
    Generates a professional PDF Celestial Analysis Report using ReportLab.
    
    Returns: absolute file path to the generated PDF report.
    """
    detection_id = detection_record["id"]
    pdf_filename = f"report_starmap_{detection_id}.pdf"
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

    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=colors.HexColor('#0F172A'),
        alignment=0
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=colors.HexColor('#3B82F6')
    )

    heading2_style = ParagraphStyle(
        'Heading2Custom',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=colors.HexColor('#1E293B'),
        spaceBefore=10,
        spaceAfter=6
    )

    body_style = ParagraphStyle(
        'BodyCustom',
        parent=styles['BodyText'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#334155')
    )

    table_header_style = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=11,
        textColor=colors.white,
        alignment=1
    )

    table_cell_style = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor('#1E293B'),
        alignment=1
    )

    elements = []

    # 1. Header Banner
    elements.append(Paragraph("StarMap AI — Celestial Analysis Report", title_style))
    elements.append(Paragraph("Digital Image Processing (DIP) & Constellation Detection Log", subtitle_style))
    elements.append(Spacer(1, 8))
    elements.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#3B82F6'), spaceAfter=15))

    # 2. Metadata Table
    c_name = detection_record.get("constellation_name") or "Unclassified Field"
    confidence = (detection_record.get("confidence_score") or 0.0) * 100
    stars_count = detection_record.get("total_stars_detected") or 0
    detected_at = detection_record.get("detected_at") or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    meta_data = [
        [
            Paragraph("<b>Scan ID:</b>", body_style), Paragraph(f"#{detection_id}", body_style),
            Paragraph("<b>Detected Match:</b>", body_style), Paragraph(f"<b>{c_name}</b>", body_style)
        ],
        [
            Paragraph("<b>Scan Date:</b>", body_style), Paragraph(str(detected_at), body_style),
            Paragraph("<b>Match Confidence:</b>", body_style), Paragraph(f"{confidence:.1f}%", body_style)
        ],
        [
            Paragraph("<b>Original Image:</b>", body_style), Paragraph(str(detection_record.get("image_filename")), body_style),
            Paragraph("<b>Stars Extracted:</b>", body_style), Paragraph(str(stars_count), body_style)
        ]
    ]

    meta_table = Table(meta_data, colWidths=[1.3*inch, 2.2*inch, 1.4*inch, 2.3*inch])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#F8FAFC')),
        ('PADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E2E8F0')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    elements.append(meta_table)
    elements.append(Spacer(1, 15))

    # 3. Image Comparison Display
    processed_file = detection_record.get("processed_filename")
    processed_path = os.path.join(UPLOADS_DIR, processed_file) if processed_file else None

    if processed_path and os.path.exists(processed_path):
        elements.append(Paragraph("Processed DIP Constellation Visualization", heading2_style))
        try:
            img = Image(processed_path, width=6.5*inch, height=3.5*inch, kind='proportional')
            elements.append(img)
            elements.append(Spacer(1, 15))
        except Exception:
            pass

    # 4. Astronomical Details Section
    if detection_record.get("latin_name"):
        elements.append(Paragraph("Constellation Encyclopedia & Astronomical Data", heading2_style))
        
        astro_data = [
            [Paragraph("<b>Latin Name</b>", table_header_style), Paragraph("<b>Constellation Family</b>", table_header_style), Paragraph("<b>Brightest Star</b>", table_header_style), Paragraph("<b>Best Viewing</b>", table_header_style)],
            [
                Paragraph(str(detection_record.get("latin_name")), table_cell_style),
                Paragraph(str(detection_record.get("family")), table_cell_style),
                Paragraph(str(detection_record.get("brightest_star")), table_cell_style),
                Paragraph(str(detection_record.get("best_viewing_month")), table_cell_style)
            ]
        ]
        astro_table = Table(astro_data, colWidths=[2.2*inch, 1.8*inch, 1.8*inch, 1.4*inch])
        astro_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E293B')),
            ('PADDING', (0, 0), (-1, -1), 6),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ]))
        elements.append(astro_table)
        elements.append(Spacer(1, 10))

        if detection_record.get("description"):
            elements.append(Paragraph(f"<b>Overview:</b> {detection_record['description']}", body_style))
            elements.append(Spacer(1, 6))
        if detection_record.get("history_lore"):
            elements.append(Paragraph(f"<b>Mythology & History:</b> {detection_record['history_lore']}", body_style))
            elements.append(Spacer(1, 15))

    # 5. Detected Star Centroids Table (Top 10)
    stars = detection_record.get("stars", [])
    if stars:
        elements.append(Paragraph("Top Extracted Star Centroid Coordinates (OpenCV Moments)", heading2_style))
        
        star_table_data = [
            [
                Paragraph("<b>Star #</b>", table_header_style),
                Paragraph("<b>Centroid X (px)</b>", table_header_style),
                Paragraph("<b>Centroid Y (px)</b>", table_header_style),
                Paragraph("<b>Pixel Intensity</b>", table_header_style),
                Paragraph("<b>Area (px²)</b>", table_header_style)
            ]
        ]

        for idx, s in enumerate(stars[:10], start=1):
            star_table_data.append([
                Paragraph(str(idx), table_cell_style),
                Paragraph(f"{s['x_coord']:.2f}", table_cell_style),
                Paragraph(f"{s['y_coord']:.2f}", table_cell_style),
                Paragraph(f"{s['brightness']:.1f}", table_cell_style),
                Paragraph(f"{s['size_area']:.1f}", table_cell_style)
            ])

        star_table = Table(star_table_data, colWidths=[1.0*inch, 1.8*inch, 1.8*inch, 1.3*inch, 1.3*inch])
        star_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3B82F6')),
            ('PADDING', (0, 0), (-1, -1), 4),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#94A3B8')),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F1F5F9')])
        ]))
        elements.append(star_table)
        elements.append(Spacer(1, 20))

    # Footer note
    elements.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#CBD5E1'), spaceAfter=10))
    elements.append(Paragraph("StarMap AI — Computer Vision & Celestial Analysis Engine | Student B.Tech Project", ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8, textColor=colors.HexColor('#94A3B8'), alignment=1)))

    doc.build(elements)
    return pdf_filepath
