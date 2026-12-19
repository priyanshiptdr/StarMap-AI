import sqlite3
import json
import os
import sys

# Ensure backend root is in sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.connection import DB_PATH, get_db_connection

def init_db():
    """Initializes SQLite database tables and populates reference constellation catalog."""
    print(f"Initializing SQLite database at: {DB_PATH}")
    conn = get_db_connection()
    cursor = conn.cursor()

    # Drop old tables if schema mismatched to ensure clean database state
    cursor.execute("DROP TABLE IF EXISTS constellations")
    cursor.execute("DROP TABLE IF EXISTS detections")
    cursor.execute("DROP TABLE IF EXISTS uploads")

    # 1. Constellations Table
    cursor.execute("""
    CREATE TABLE constellations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        description TEXT NOT NULL,
        brightest_star TEXT NOT NULL,
        best_viewing_season TEXT NOT NULL,
        pattern_template TEXT NOT NULL
    );
    """)

    # 2. Uploads Table
    cursor.execute("""
    CREATE TABLE uploads (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        file_id TEXT NOT NULL UNIQUE,
        filename TEXT NOT NULL,
        filepath TEXT NOT NULL,
        file_size INTEGER NOT NULL,
        uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)

    # 3. Detections Table
    cursor.execute("""
    CREATE TABLE detections (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        file_id TEXT NOT NULL,
        filename TEXT NOT NULL,
        constellation_id INTEGER,
        constellation_name TEXT NOT NULL,
        confidence_score REAL NOT NULL,
        stars_detected_count INTEGER NOT NULL,
        processed_image_path TEXT,
        pdf_report_path TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (constellation_id) REFERENCES constellations (id)
    );
    """)

    # Normalized 2D Relative Coordinate Star Patterns [0..1] for Pattern Matching
    constellations_catalog = [
        {
            "name": "Orion",
            "description": "One of the most prominent constellations in the night sky. Famous for Orion's Belt formed by Alnitak, Alnilam, and Mintaka.",
            "brightest_star": "Rigel (Beta Orionis) / Betelgeuse",
            "best_viewing_season": "Winter (December - February)",
            "pattern_template": json.dumps({
                "star_count": 7,
                "relative_points": [
                    [0.25, 0.20], [0.75, 0.22], [0.35, 0.50],
                    [0.50, 0.50], [0.65, 0.50], [0.30, 0.85], [0.75, 0.82]
                ]
            })
        },
        {
            "name": "Ursa Major",
            "description": "Contains the world-famous Big Dipper asterism. Used as a primary celestial pointer to locate Polaris (The North Star).",
            "brightest_star": "Alioth (Epsilon Ursae Majoris)",
            "best_viewing_season": "Spring (April - June)",
            "pattern_template": json.dumps({
                "star_count": 7,
                "relative_points": [
                    [0.10, 0.70], [0.25, 0.58], [0.40, 0.52],
                    [0.55, 0.50], [0.53, 0.80], [0.82, 0.78], [0.85, 0.45]
                ]
            })
        },
        {
            "name": "Cassiopeia",
            "description": "Forming a distinctive 'W' or 'M' shape across the northern Milky Way sky opposite the Big Dipper.",
            "brightest_star": "Shedar (Alpha Cassiopeiae)",
            "best_viewing_season": "Autumn (October - December)",
            "pattern_template": json.dumps({
                "star_count": 5,
                "relative_points": [
                    [0.10, 0.30], [0.30, 0.70], [0.50, 0.40], [0.72, 0.80], [0.90, 0.35]
                ]
            })
        },
        {
            "name": "Leo",
            "description": "A major zodiac constellation featuring the distinctive 'Sickle' asterism that resembles a backward question mark.",
            "brightest_star": "Regulus (Alpha Leonis)",
            "best_viewing_season": "Spring (March - May)",
            "pattern_template": json.dumps({
                "star_count": 6,
                "relative_points": [
                    [0.35, 0.25], [0.30, 0.15], [0.20, 0.20],
                    [0.45, 0.55], [0.75, 0.30], [0.90, 0.45]
                ]
            })
        },
        {
            "name": "Scorpius",
            "brightest_star": "Antares (Alpha Scorpii)",
            "description": "A striking southern zodiac constellation featuring the bright red supergiant star Antares at its heart and a curved stinger tail.",
            "best_viewing_season": "Summer (June - August)",
            "pattern_template": json.dumps({
                "star_count": 7,
                "relative_points": [
                    [0.15, 0.20], [0.20, 0.35], [0.35, 0.45],
                    [0.45, 0.65], [0.55, 0.85], [0.75, 0.75], [0.80, 0.65]
                ]
            })
        }
    ]

    for item in constellations_catalog:
        cursor.execute("""
        INSERT INTO constellations 
        (name, description, brightest_star, best_viewing_season, pattern_template)
        VALUES (?, ?, ?, ?, ?)
        """, (
            item["name"],
            item["description"],
            item["brightest_star"],
            item["best_viewing_season"],
            item["pattern_template"]
        ))

    conn.commit()
    conn.close()
    print("Database schema reset and catalog successfully seeded!")

if __name__ == "__main__":
    init_db()
