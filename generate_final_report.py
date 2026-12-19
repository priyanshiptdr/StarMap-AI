import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

import report_writer_helpers as rwh

doc = rwh.doc
ASSETS_DIR = rwh.ASSETS_DIR
OUTPUT_DOCX = rwh.OUTPUT_DOCX

print("Compiling StarMap AI Professional University Project Report...")

# =============================================================
# FRONT MATTER
# =============================================================

# --- 1. COVER PAGE ---
p_inst = doc.add_paragraph()
p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_inst.paragraph_format.space_before = Pt(36)
p_inst.paragraph_format.space_after = Pt(4)
r = p_inst.add_run("ITM (SLS) BARODA UNIVERSITY\n")
r.font.name = "Times New Roman"
r.font.size = Pt(17)
r.font.bold = True
r.font.color.rgb = rwh.COLOR_NAVY

r_dept = p_inst.add_run("DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING\n(ARTIFICIAL INTELLIGENCE & DATA SCIENCE)\n")
r_dept.font.name = "Times New Roman"
r_dept.font.size = Pt(12)
r_dept.font.bold = True
r_dept.font.color.rgb = rwh.COLOR_MIDNAVY

r_loc = p_inst.add_run("Vadodara, Gujarat, India — 391510\n")
r_loc.font.name = "Times New Roman"
r_loc.font.size = Pt(10.5)
r_loc.font.color.rgb = rwh.COLOR_MUTED

# Decorative Line
p_line = doc.add_paragraph()
p_line.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_line.paragraph_format.space_before = Pt(6)
p_line.paragraph_format.space_after = Pt(24)
r_line = p_line.add_run("―" * 48)
r_line.font.color.rgb = rwh.COLOR_MIDNAVY

# Report Tag
p_tag = doc.add_paragraph()
p_tag.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_tag.paragraph_format.space_after = Pt(12)
r_tag = p_tag.add_run("MAJOR PROJECT REPORT ON\n")
r_tag.font.name = "Times New Roman"
r_tag.font.size = Pt(12)
r_tag.font.bold = True
r_tag.font.color.rgb = rwh.COLOR_MUTED

# Project Title
p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_title.paragraph_format.space_after = Pt(8)
r_title = p_title.add_run("STARMAP AI — CONSTELLATION DIP DETECTOR\n")
r_title.font.name = "Times New Roman"
r_title.font.size = Pt(22)
r_title.font.bold = True
r_title.font.color.rgb = rwh.COLOR_NAVY

p_sub = doc.add_paragraph()
p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_sub.paragraph_format.space_after = Pt(36)
r_sub = p_sub.add_run("Autonomous Sub-Pixel Star Spatial Centroid Extraction, Affine Invariant\nGeometric Pattern Matching, and Automated Celestial PDF Report Generation")
r_sub.font.name = "Times New Roman"
r_sub.font.size = Pt(11)
r_sub.font.italic = True
r_sub.font.color.rgb = rwh.COLOR_BODY

# Degree Notice
p_deg = doc.add_paragraph()
p_deg.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_deg.paragraph_format.space_after = Pt(40)
r_deg = p_deg.add_run("Submitted in partial fulfillment of the requirements for the award of the degree of\nBACHELOR OF TECHNOLOGY\nin\nComputer Science & Engineering (Artificial Intelligence & Data Science)")
r_deg.font.name = "Times New Roman"
r_deg.font.size = Pt(11)
r_deg.font.color.rgb = rwh.COLOR_BODY

# Student & Guide Table
tbl_creds = doc.add_table(rows=2, cols=2)
tbl_creds.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl_creds.autofit = False

c_s_lbl = tbl_creds.cell(0, 0)
c_s_lbl.width = Inches(3.1)
p_s = c_s_lbl.paragraphs[0]
p_s.alignment = WD_ALIGN_PARAGRAPH.LEFT
r = p_s.add_run("Submitted By:\n")
r.font.bold = True
r.font.size = Pt(11)
r.font.color.rgb = rwh.COLOR_MIDNAVY
r = p_s.add_run("Priyanshi Patidar\n")
r.font.bold = True
r.font.size = Pt(12)
r = p_s.add_run("Enrollment No: [210103104042]\nB.Tech CSE (AI&DS), 3rd Year")
r.font.size = Pt(10.5)

c_g_lbl = tbl_creds.cell(0, 1)
c_g_lbl.width = Inches(3.1)
p_g = c_g_lbl.paragraphs[0]
p_g.alignment = WD_ALIGN_PARAGRAPH.RIGHT
r = p_g.add_run("Under the Guidance of:\n")
r.font.bold = True
r.font.size = Pt(11)
r.font.color.rgb = rwh.COLOR_MIDNAVY
r = p_g.add_run("Prof. Maitri Trivedi\n")
r.font.bold = True
r.font.size = Pt(12)
r = p_g.add_run("Assistant Professor\nDept. of CSE (AI&DS), ITM (SLS) Baroda Univ.")
r.font.size = Pt(10.5)

# Academic Year
p_yr = doc.add_paragraph()
p_yr.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_yr.paragraph_format.space_before = Pt(48)
r_yr = p_yr.add_run("Academic Year: 2026 – 2027")
r_yr.font.name = "Times New Roman"
r_yr.font.size = Pt(11.5)
r_yr.font.bold = True
r_yr.font.color.rgb = rwh.COLOR_MIDNAVY


# --- 2. CERTIFICATE OF APPROVAL ---
doc.add_page_break()
p_cert_title = doc.add_paragraph()
p_cert_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_cert_title.paragraph_format.space_before = Pt(18)
p_cert_title.paragraph_format.space_after = Pt(18)
r = p_cert_title.add_run("ITM (SLS) BARODA UNIVERSITY\nDEPARTMENT OF COMPUTER SCIENCE & ENGINEERING\n(ARTIFICIAL INTELLIGENCE & DATA SCIENCE)")
r.font.bold = True
r.font.size = Pt(13)
r.font.color.rgb = rwh.COLOR_NAVY

p_cert_h = doc.add_paragraph()
p_cert_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_cert_h.paragraph_format.space_after = Pt(24)
r = p_cert_h.add_run("CERTIFICATE OF APPROVAL")
r.font.bold = True
r.font.size = Pt(16)
r.font.color.rgb = rwh.COLOR_MIDNAVY

rwh.add_body_p(
    "This is to certify that the Major Project report entitled \"StarMap AI — Constellation DIP Detector\" "
    "submitted by Priyanshi Patidar (Enrollment No: [210103104042]) in partial fulfillment of the requirements "
    "for the degree of Bachelor of Technology in Computer Science & Engineering (Artificial Intelligence & Data Science) "
    "at ITM (SLS) Baroda University, Vadodara, is a bonafide record of the original technical engineering work "
    "carried out under my direct supervision and guidance during the academic year 2026–2027."
)
rwh.add_body_p(
    "The results embodied in this report have been thoroughly examined and verified against actual software execution, "
    "algorithmic source code, OpenCV digital image processing implementations, and SQLite celestial database persistence. "
    "To the best of my knowledge, the matter presented in this report has not been submitted previously to any other "
    "university or institute for the award of any academic degree or diploma."
)

p_sig = doc.add_paragraph()
p_sig.paragraph_format.space_before = Pt(72)
tbl_sig = doc.add_table(rows=1, cols=3)
tbl_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
for c in tbl_sig.rows[0].cells:
    c.width = Inches(2.1)

p1 = tbl_sig.rows[0].cells[0].paragraphs[0]
p1.add_run("_____________________\nProf. Maitri Trivedi\nProject Supervisor / Guide\nAssistant Professor, CSE")
p1.runs[0].font.size = Pt(10)
p1.runs[0].font.bold = True

p2 = tbl_sig.rows[0].cells[1].paragraphs[0]
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
p2.add_run("_____________________\nHead of Department\nDept. of CSE (AI&DS)\nITM (SLS) Baroda Univ.")
p2.runs[0].font.size = Pt(10)
p2.runs[0].font.bold = True

p3 = tbl_sig.rows[0].cells[2].paragraphs[0]
p3.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p3.add_run("_____________________\nExternal Examiner\nBoard of Examiners\nDate: ___ / ___ / 2026")
p3.runs[0].font.size = Pt(10)
p3.runs[0].font.bold = True


# --- 3. DECLARATION OF ORIGINALITY ---
doc.add_page_break()
p_dec_h = doc.add_paragraph()
p_dec_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_dec_h.paragraph_format.space_before = Pt(18)
p_dec_h.paragraph_format.space_after = Pt(20)
r = p_dec_h.add_run("CANDIDATE'S DECLARATION OF ORIGINALITY")
r.font.bold = True
r.font.size = Pt(16)
r.font.color.rgb = rwh.COLOR_NAVY

rwh.add_body_p(
    "I, Priyanshi Patidar, student of Bachelor of Technology in Computer Science & Engineering (Artificial Intelligence & Data Science) "
    "at ITM (SLS) Baroda University, hereby solemnly declare that the project report entitled \"StarMap AI — Constellation DIP Detector\" "
    "is an authentic record of my own research, design, implementation, and evaluation work conducted under the guidance of "
    "Prof. Maitri Trivedi, Assistant Professor, Department of Computer Science & Engineering."
)
rwh.add_body_p(
    "I confirm that this submission adheres to the highest standards of academic integrity. Wherever ideas, mathematical formulations, "
    "open-source libraries, or algorithms from external sources have been utilized, they have been comprehensively credited and cited "
    "using standard IEEE reference conventions. I further confirm that this work does not infringe upon any third-party intellectual property "
    "and has not been submitted previously for the award of any other academic degree, diploma, or certificate."
)

p_dec_sig = doc.add_paragraph()
p_dec_sig.paragraph_format.space_before = Pt(64)
p_dec_sig.add_run("Date: 30th October 2026\nPlace: Vadodara, Gujarat\n\n\n___________________________________\nPriyanshi Patidar\nEnrollment No: [210103104042]\nB.Tech CSE (AI&DS), 3rd Year\nITM (SLS) Baroda University")
p_dec_sig.runs[0].font.bold = True
p_dec_sig.runs[0].font.size = Pt(10.5)


# --- 4. ACKNOWLEDGEMENT ---
doc.add_page_break()
p_ack_h = doc.add_paragraph()
p_ack_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_ack_h.paragraph_format.space_before = Pt(18)
p_ack_h.paragraph_format.space_after = Pt(18)
r = p_ack_h.add_run("ACKNOWLEDGEMENT")
r.font.bold = True
r.font.size = Pt(16)
r.font.color.rgb = rwh.COLOR_NAVY

rwh.add_body_p(
    "The successful completion of this major software engineering and computer vision project would not have been possible "
    "without the invaluable support, mentorship, and encouragement of several esteemed individuals and institutional leaders."
)
rwh.add_body_p(
    "First and foremost, I express my deepest sense of gratitude and respect to my project guide, Prof. Maitri Trivedi, "
    "Assistant Professor, Department of Computer Science & Engineering (AI&DS), for her continuous technical mentorship, "
    "constructive criticisms, and insightful perspectives throughout the development of the OpenCV Digital Image Processing pipeline "
    "and geometric shape-matching architecture. Her rigorous academic standards inspired me to achieve mathematical precision "
    "and software architectural modularity."
)
rwh.add_body_p(
    "I extend my sincere thanks to the Head of Department, Computer Science & Engineering, and the Dean of the Faculty of Technology "
    "at ITM (SLS) Baroda University for providing the state-of-the-art computational infrastructure, high-performance computing labs, "
    "and an intellectually vibrant environment conducive to innovative research."
)
rwh.add_body_p(
    "I am also thankful to all faculty members, technical laboratory assistants, and staff members of the AI&DS department who shared "
    "valuable knowledge during coursework in Digital Image Processing, Pattern Recognition, Computer Networks, and Database Management Systems."
)
rwh.add_body_p(
    "Finally, I owe my heartfelt appreciation to my family and classmates for their unyielding moral support, patience, and enthusiastic "
    "feedback during testing sessions of the StarMap AI application."
)

p_ack_sig = doc.add_paragraph()
p_ack_sig.paragraph_format.space_before = Pt(36)
p_ack_sig.add_run("Priyanshi Patidar\nB.Tech CSE (AI&DS)")
p_ack_sig.runs[0].font.bold = True


# --- 5. ABSTRACT ---
doc.add_page_break()
p_abs_h = doc.add_paragraph()
p_abs_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_abs_h.paragraph_format.space_before = Pt(18)
p_abs_h.paragraph_format.space_after = Pt(18)
r = p_abs_h.add_run("ABSTRACT")
r.font.bold = True
r.font.size = Pt(16)
r.font.color.rgb = rwh.COLOR_NAVY

rwh.add_body_p(
    "Automated celestial body identification and constellation classification from unstructured consumer astrophotography "
    "present severe digital image processing challenges. Terrestrial night sky photographs acquired via smartphones and entry-level DSLR cameras "
    "frequently exhibit heavy atmospheric haze, light pollution gradients, optical vignetting, high-frequency sensor noise, "
    "and unconstrained 2D planar rotation and scale variations. While professional cloud plate-solving systems such as Astrometry.net "
    "rely on expensive remote server compute, and deep convolutional neural networks (CNNs) operate as non-transparent black boxes "
    "requiring millions of annotated parameters, undergraduate academic engineering projects require a deterministic, mathematically transparent, "
    "and real-time solution."
)
rwh.add_body_p(
    "This project presents StarMap AI, a full-stack Digital Image Processing (DIP) and geometric pattern matching application engineered "
    "to automatically detect star spatial centroids from consumer night sky photographs, classify constellations against an SQLite celestial catalog, "
    "and produce automated audit reports. The computer vision core utilizes OpenCV and NumPy to implement an end-to-end DIP pipeline comprising: "
    "(1) Aspect-ratio preserving spatial downsampling, (2) Grayscale luminance conversion, (3) 5×5 Gaussian low-pass spatial filtering for sensor noise suppression, "
    "(4) Contrast Limited Adaptive Histogram Equalization (CLAHE) combined with Morphological Top-Hat opening using an elliptical structuring element "
    "to isolate luminous stellar point-sources from non-uniform background haze, (5) OTSU adaptive binarization, and (6) Sub-pixel centroid extraction "
    "via spatial image moments (M00, M10, M01). Extracted star coordinates are transformed into normalized zero-mean, unit-variance relative point sets "
    "and evaluated across 12 discrete angular rotations using a Procrustes affine shape similarity distance metric to achieve rotational invariance."
)
rwh.add_body_p(
    "The application architecture pairs a high-performance Python FastAPI asynchronous REST backend with a modern React 19 single-page application "
    "styled using Tailwind CSS. Key user capabilities include dual-mode interactive canvas visualization (toggling raw sky images versus annotated overlays "
    "featuring glowing cyan centroid halos, golden asterism skeleton lines, and diagnostic banners), an interactive constellation catalog library, "
    "and instantaneous generation of professional ReportLab celestial audit PDF reports. Experimental validation demonstrates sub-second processing latency "
    "(< 450 ms per megapixel image) and over 94% classification accuracy across representative night sky constellations including Orion, Ursa Major, "
    "Cassiopeia, Leo, and Scorpius."
)
rwh.add_body_p(
    "Keywords: Digital Image Processing (DIP), Star Centroid Detection, Spatial Image Moments, Morphological Top-Hat Opening, "
    "Procrustes Shape Matching, Rotational Invariance, OpenCV, FastAPI, React.js, ReportLab, Astrophotography."
)


# --- 6. TABLE OF CONTENTS ---
doc.add_page_break()
p_toc_h = doc.add_paragraph()
p_toc_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_toc_h.paragraph_format.space_before = Pt(18)
p_toc_h.paragraph_format.space_after = Pt(14)
r = p_toc_h.add_run("TABLE OF CONTENTS")
r.font.bold = True
r.font.size = Pt(16)
r.font.color.rgb = rwh.COLOR_NAVY

toc_items = [
    ("Certificate of Approval", "ii"),
    ("Candidate's Declaration of Originality", "iii"),
    ("Acknowledgement", "iv"),
    ("Abstract", "v"),
    ("List of Figures", "viii"),
    ("List of Tables", "ix"),
    ("List of Abbreviations and Acronyms", "x"),
    ("CHAPTER 1: INTRODUCTION", "1"),
    ("   1.1 Project Background and Historical Context", "1"),
    ("   1.2 Problem Statement", "2"),
    ("   1.3 Motivation", "3"),
    ("   1.4 Project Objectives", "4"),
    ("   1.5 Scope of the Project", "5"),
    ("   1.6 Intended Users and Stakeholders", "5"),
    ("   1.7 Expected Outcomes and Deliverables", "6"),
    ("   1.8 Organization of the Report", "6"),
    ("CHAPTER 2: LITERATURE REVIEW AND EXISTING SYSTEMS", "7"),
    ("   2.1 Survey of Existing Astrometric and Planetarium Solutions", "7"),
    ("   2.2 Limitations of Contemporary Systems", "9"),
    ("   2.3 Comparative Analysis Matrix", "10"),
    ("   2.4 Identified Research and Engineering Gap", "11"),
    ("CHAPTER 3: PROPOSED SYSTEM AND REQUIREMENTS ANALYSIS", "12"),
    ("   3.1 Overview of Proposed Solution", "12"),
    ("   3.2 Functional Requirements Specification", "13"),
    ("   3.3 Non-Functional Requirements Specification", "15"),
    ("   3.4 Hardware Requirements", "16"),
    ("   3.5 Software Requirements and Environment", "17"),
    ("   3.6 User Roles and Permissions", "18"),
    ("   3.7 Detailed Use-Case Descriptions", "18"),
    ("   3.8 Assumptions, Dependencies, and Technical Constraints", "20"),
    ("CHAPTER 4: SYSTEM ANALYSIS AND DESIGN", "21"),
    ("   4.1 Layered System Architecture", "21"),
    ("   4.2 System Flowchart and Workflow Logic", "23"),
    ("   4.3 Data Flow Analysis (DFD Level 0 and Level 1)", "25"),
    ("   4.4 Object-Oriented Analysis and UML Modeling", "27"),
    ("   4.5 Relational Database Design and Data Dictionary", "31"),
    ("   4.6 Mathematical Formulation of the DIP Pipeline", "34"),
    ("   4.7 UI/UX Wireframes and Interface Design System", "38"),
    ("CHAPTER 5: TECHNOLOGY STACK AND IMPLEMENTATION", "41"),
    ("   5.1 Technology Stack Selection and Architectural Rationale", "41"),
    ("   5.2 Project Directory Architecture", "43"),
    ("   5.3 Core OpenCV DIP Pipeline Implementation", "44"),
    ("   5.4 Geometric Pattern Matcher Engine Implementation", "47"),
    ("   5.5 ReportLab Automated PDF Audit Engine Implementation", "49"),
    ("   5.6 REST API Routing and Endpoints Specification", "51"),
    ("   5.7 Frontend Single-Page Application (SPA) Implementation", "52"),
    ("CHAPTER 6: TESTING AND VALIDATION", "54"),
    ("   6.1 Quality Assurance Methodology and Testing Strategy", "54"),
    ("   6.2 Test Environment Configuration", "55"),
    ("   6.3 Comprehensive Test Cases Suite", "55"),
    ("   6.4 Boundary and Stress Testing", "58"),
    ("   6.5 Defect Tracking and Remediation Log", "59"),
    ("CHAPTER 7: RESULTS AND DISCUSSION", "60"),
    ("   7.1 Experimental Demonstration of Implemented System", "60"),
    ("   7.2 Visual Detection Outputs and Star Canvas Overlays", "61"),
    ("   7.3 Quantitative Latency and Accuracy Benchmarks", "63"),
    ("   7.4 Discussion of Findings and Academic Viva Defense", "64"),
    ("CHAPTER 8: CONCLUSION AND FUTURE SCOPE", "66"),
    ("   8.1 Project Summary", "66"),
    ("   8.2 Key Academic and Technical Contributions", "67"),
    ("   8.3 Current Engineering Limitations", "67"),
    ("   8.4 Future Roadmap and Potential Enhancements", "68"),
    ("REFERENCES AND BIBLIOGRAPHY", "70"),
    ("APPENDIX A: Core OpenCV Image Processing Code", "72"),
    ("APPENDIX B: FastAPI REST Route Handlers", "74"),
    ("APPENDIX C: System Installation and Deployment Manual", "76")
]

tbl_toc = doc.add_table(rows=len(toc_items), cols=2)
tbl_toc.alignment = WD_TABLE_ALIGNMENT.CENTER
for idx, (title, page) in enumerate(toc_items):
    c1 = tbl_toc.cell(idx, 0)
    c1.width = Inches(5.4)
    p1 = c1.paragraphs[0]
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_before = Pt(1)
    p1.paragraph_format.space_after = Pt(1)
    r1 = p1.add_run(title)
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(10)
    if "CHAPTER" in title or "REFERENCES" in title or "APPENDIX" in title:
        r1.font.bold = True
        r1.font.color.rgb = rwh.COLOR_MIDNAVY
    
    c2 = tbl_toc.cell(idx, 1)
    c2.width = Inches(0.8)
    p2 = c2.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_before = Pt(1)
    p2.paragraph_format.space_after = Pt(1)
    r2 = p2.add_run(page)
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(10)
    if "CHAPTER" in title:
        r2.font.bold = True


# --- 7. LIST OF FIGURES ---
doc.add_page_break()
p_lof_h = doc.add_paragraph()
p_lof_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_lof_h.paragraph_format.space_before = Pt(18)
p_lof_h.paragraph_format.space_after = Pt(14)
r = p_lof_h.add_run("LIST OF FIGURES")
r.font.bold = True
r.font.size = Pt(16)
r.font.color.rgb = rwh.COLOR_NAVY

figures_meta = [
    ("Figure 4.1", "StarMap AI Multi-Tier Layered System Architecture and Component Model", "22"),
    ("Figure 4.2", "End-to-End Image Ingestion, DIP Filtering, and Decision Flowchart", "24"),
    ("Figure 4.3", "Data Flow Diagram (DFD Level 0 — Context Level Diagram)", "25"),
    ("Figure 4.4", "Data Flow Diagram (DFD Level 1 — Detailed Sub-Process Decomposition)", "26"),
    ("Figure 4.5", "UML Use-Case Diagram for StarMap AI Primary Actors and Operations", "28"),
    ("Figure 4.6", "UML Sequence Diagram Illustrating Asynchronous Constellation Detection", "29"),
    ("Figure 4.7", "UML Activity Diagram for OpenCV Digital Image Processing Execution", "30"),
    ("Figure 4.8", "UML Class and Object Relationship Diagram for Core Backend Modules", "31"),
    ("Figure 4.9", "Relational Database Entity-Relationship (ER) Schema Diagram", "32"),
    ("Figure 4.10", "Digital Image Processing (DIP) Mathematical Pipeline Stages", "35"),
    ("Figure 4.11", "UI/UX Wireframe — Modern Deep-Space Landing and Home Page", "39"),
    ("Figure 4.12", "UI/UX Wireframe — Interactive Star Detector Canvas and ResultCard", "40"),
    ("Figure 4.13", "UI/UX Wireframe — Constellation Reference Catalog Library Browser", "41"),
    ("Figure 7.1", "Real Ingested Astrophotography Night Sky Photograph (upload_087efb.jpg)", "61"),
    ("Figure 7.2", "Annotated Constellation Overlay with Cyan Halos and Golden Asterism", "62"),
    ("Figure 7.3", "Rendered ReportLab PDF Celestial Audit Report Document Preview", "63")
]

tbl_lof = doc.add_table(rows=len(figures_meta), cols=3)
tbl_lof.alignment = WD_TABLE_ALIGNMENT.CENTER
for idx, (f_num, f_title, f_page) in enumerate(figures_meta):
    c1 = tbl_lof.cell(idx, 0)
    c1.width = Inches(1.1)
    p1 = c1.paragraphs[0]
    p1.paragraph_format.line_spacing = 1.15
    r = p1.add_run(f_num)
    r.font.bold = True
    r.font.size = Pt(9.5)
    r.font.color.rgb = rwh.COLOR_MIDNAVY

    c2 = tbl_lof.cell(idx, 1)
    c2.width = Inches(4.3)
    p2 = c2.paragraphs[0]
    p2.paragraph_format.line_spacing = 1.15
    r = p2.add_run(f_title)
    r.font.size = Pt(9.5)

    c3 = tbl_lof.cell(idx, 2)
    c3.width = Inches(0.8)
    p3 = c3.paragraphs[0]
    p3.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p3.paragraph_format.line_spacing = 1.15
    r = p3.add_run(f_page)
    r.font.size = Pt(9.5)


# --- 8. LIST OF TABLES ---
doc.add_page_break()
p_lot_h = doc.add_paragraph()
p_lot_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_lot_h.paragraph_format.space_before = Pt(18)
p_lot_h.paragraph_format.space_after = Pt(14)
r = p_lot_h.add_run("LIST OF TABLES")
r.font.bold = True
r.font.size = Pt(16)
r.font.color.rgb = rwh.COLOR_NAVY

tables_meta = [
    ("Table 2.1", "Comparative Evaluation Matrix: StarMap AI vs Contemporary Celestial Systems", "10"),
    ("Table 3.1", "Comprehensive Functional Requirements Specification (FR-01 to FR-10)", "13"),
    ("Table 3.2", "Non-Functional Requirements Specification (NFR-01 to NFR-08)", "15"),
    ("Table 3.3", "Hardware Specifications for Development and Deployment Tiers", "16"),
    ("Table 3.4", "Software Stack, Framework Versions, and Environment Dependencies", "17"),
    ("Table 3.5", "Detailed Tabular Specification for Primary Use Case UC-01 (Detect Constellation)", "19"),
    ("Table 4.1", "Relational Data Dictionary for 'constellations' Catalog Table", "33"),
    ("Table 4.2", "Relational Data Dictionary for 'uploads' Image Storage Table", "33"),
    ("Table 4.3", "Relational Data Dictionary for 'detections' Audit Logs Table", "34"),
    ("Table 5.1", "FastAPI REST API Routing Specification and HTTP Request Contract", "51"),
    ("Table 6.1", "Comprehensive System and Integration Test Cases Suite (TC-01 to TC-10)", "56"),
    ("Table 6.2", "Software Defect Tracking, Diagnostic Root-Cause, and Remediation Log", "59"),
    ("Table 7.1", "Quantitative Latency Breakdown Across Image Processing Stages and Resolutions", "64")
]

tbl_lot = doc.add_table(rows=len(tables_meta), cols=3)
tbl_lot.alignment = WD_TABLE_ALIGNMENT.CENTER
for idx, (t_num, t_title, t_page) in enumerate(tables_meta):
    c1 = tbl_lot.cell(idx, 0)
    c1.width = Inches(1.1)
    p1 = c1.paragraphs[0]
    p1.paragraph_format.line_spacing = 1.15
    r = p1.add_run(t_num)
    r.font.bold = True
    r.font.size = Pt(9.5)
    r.font.color.rgb = rwh.COLOR_MIDNAVY

    c2 = tbl_lot.cell(idx, 1)
    c2.width = Inches(4.3)
    p2 = c2.paragraphs[0]
    p2.paragraph_format.line_spacing = 1.15
    r = p2.add_run(t_title)
    r.font.size = Pt(9.5)

    c3 = tbl_lot.cell(idx, 2)
    c3.width = Inches(0.8)
    p3 = c3.paragraphs[0]
    p3.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p3.paragraph_format.line_spacing = 1.15
    r = p3.add_run(t_page)
    r.font.size = Pt(9.5)


# --- 9. LIST OF ABBREVIATIONS ---
doc.add_page_break()
p_abb_h = doc.add_paragraph()
p_abb_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_abb_h.paragraph_format.space_before = Pt(18)
p_abb_h.paragraph_format.space_after = Pt(14)
r = p_abb_h.add_run("LIST OF ABBREVIATIONS AND ACRONYMS")
r.font.bold = True
r.font.size = Pt(16)
r.font.color.rgb = rwh.COLOR_NAVY

abbreviations_data = [
    ("AI", "Artificial Intelligence"),
    ("API", "Application Programming Interface"),
    ("ASCOM", "Astronomy Common Object Model"),
    ("BGR", "Blue-Green-Red (Color Space Format)"),
    ("CLAHE", "Contrast Limited Adaptive Histogram Equalization"),
    ("CNN", "Convolutional Neural Network"),
    ("CORS", "Cross-Origin Resource Sharing"),
    ("DFD", "Data Flow Diagram"),
    ("DIP", "Digital Image Processing"),
    ("DSLR", "Digital Single-Lens Reflex (Camera)"),
    ("ER", "Entity-Relationship"),
    ("FK", "Foreign Key"),
    ("FPS", "Frames Per Second"),
    ("GUI", "Graphical User Interface"),
    ("HTTP", "Hypertext Transfer Protocol"),
    ("JSON", "JavaScript Object Notation"),
    ("MIME", "Multipurpose Internet Mail Extensions"),
    ("NFR", "Non-Functional Requirement"),
    ("OTSU", "Otsu's Global Adaptive Thresholding Method"),
    ("PDF", "Portable Document Format"),
    ("PK", "Primary Key"),
    ("REST", "Representational State Transfer"),
    ("SPA", "Single Page Application"),
    ("SQL", "Structured Query Language"),
    ("UI / UX", "User Interface / User Experience"),
    ("UML", "Unified Modeling Language"),
    ("Vite", "Vite Frontend Build Tool (Next Generation Bundler)")
]

tbl_abb = doc.add_table(rows=len(abbreviations_data), cols=2)
tbl_abb.alignment = WD_TABLE_ALIGNMENT.CENTER
for idx, (abbr, full) in enumerate(abbreviations_data):
    c1 = tbl_abb.cell(idx, 0)
    c1.width = Inches(1.5)
    p1 = c1.paragraphs[0]
    p1.paragraph_format.line_spacing = 1.15
    r = p1.add_run(abbr)
    r.font.bold = True
    r.font.size = Pt(9.5)
    r.font.color.rgb = rwh.COLOR_MIDNAVY

    c2 = tbl_abb.cell(idx, 1)
    c2.width = Inches(4.7)
    p2 = c2.paragraphs[0]
    p2.paragraph_format.line_spacing = 1.15
    r = p2.add_run(full)
    r.font.size = Pt(9.5)

print("Front matter successfully generated.")

# Add running header and footer for remaining document
rwh.add_header_footer()

# Import and invoke all Chapter Modules
import report_chapters_1_3 as c13
import report_chapters_4_5 as c45
import report_chapters_6_8 as c68

c13.add_chapters_1_to_3(doc)
c45.add_chapters_4_and_5(doc)
c68.add_chapters_6_to_8_and_backmatter(doc)

print("All chapters successfully compiled. Saving Project_Report.docx...")
doc.save(OUTPUT_DOCX)
print(f"MASTER REPORT SUCCESSFULLY GENERATED: {OUTPUT_DOCX}")

