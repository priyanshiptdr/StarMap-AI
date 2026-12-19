import sqlite3
import json
import os

# Path to database file
DB_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(DB_DIR, "starmap.db")

def init_db():
    """Initialize SQLite database schema and seed initial constellation catalog data."""
    print(f"Initializing database at: {DB_PATH}")
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create Constellations table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS constellations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        latin_name TEXT NOT NULL,
        abbreviation TEXT NOT NULL,
        family TEXT NOT NULL,
        brightest_star TEXT NOT NULL,
        main_stars_count INTEGER NOT NULL,
        description TEXT NOT NULL,
        history_lore TEXT NOT NULL,
        best_viewing_month TEXT NOT NULL,
        template_pattern TEXT NOT NULL
    );
    """)

    # Create Detections History table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS detections (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        image_filename TEXT NOT NULL,
        processed_filename TEXT NOT NULL,
        detected_constellation_id INTEGER,
        constellation_name TEXT,
        confidence_score REAL NOT NULL,
        total_stars_detected INTEGER NOT NULL,
        detected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        pdf_report_path TEXT,
        FOREIGN KEY (detected_constellation_id) REFERENCES constellations (id)
    );
    """)

    # Create Stars table for detected star coordinates per scan
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS detected_stars (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        detection_id INTEGER NOT NULL,
        x_coord REAL NOT NULL,
        y_coord REAL NOT NULL,
        brightness REAL NOT NULL,
        size_area REAL NOT NULL,
        FOREIGN KEY (detection_id) REFERENCES detections (id) ON DELETE CASCADE
    );
    """)

    # Seed Constellations Data with Normalized Star Pattern Templates (2D relative coordinates [0..1])
    constellations_seed = [
        {
            "name": "Orion",
            "latin_name": "Orion (The Hunter)",
            "abbreviation": "Ori",
            "family": "Orion Family",
            "brightest_star": "Rigel (Beta Orionis) / Betelgeuse",
            "main_stars_count": 7,
            "description": "One of the most recognizable constellations in the night sky. Located on the celestial equator and visible throughout the world.",
            "history_lore": "Named after Orion, a giant hunter in Greek mythology whom Zeus placed among the stars upon his death.",
            "best_viewing_month": "January / February",
            "template_pattern": json.dumps({
                "stars": [
                    {"id": 0, "name": "Betelgeuse", "x": 0.25, "y": 0.20}, # Top Left (Shoulder)
                    {"id": 1, "name": "Bellatrix", "x": 0.75, "y": 0.22},  # Top Right (Shoulder)
                    {"id": 2, "name": "Alnitak", "x": 0.35, "y": 0.50},    # Belt 1
                    {"id": 3, "name": "Alnilam", "x": 0.50, "y": 0.50},    # Belt 2
                    {"id": 4, "name": "Mintaka", "x": 0.65, "y": 0.50},    # Belt 3
                    {"id": 5, "name": "Saiph", "x": 0.30, "y": 0.85},      # Bottom Left (Knee)
                    {"id": 6, "name": "Rigel", "x": 0.75, "y": 0.82}       # Bottom Right (Knee)
                ],
                "lines": [[0,1], [0,2], [1,4], [2,3], [3,4], [2,5], [4,6]]
            })
        },
        {
            "name": "Ursa Major",
            "latin_name": "Ursa Major (Great Bear / Big Dipper)",
            "abbreviation": "UMa",
            "family": "Ursa Major Family",
            "brightest_star": "Alioth (Epsilon Ursae Majoris)",
            "main_stars_count": 7,
            "description": "Contains the famous Big Dipper asterism. Used for navigation to locate Polaris (the North Star).",
            "history_lore": "In Greek mythology, Zeus turned the nymph Callisto into a bear to protect her from his jealous wife Hera.",
            "best_viewing_month": "April",
            "template_pattern": json.dumps({
                "stars": [
                    {"id": 0, "name": "Alkaid", "x": 0.10, "y": 0.70},   # Handle tip
                    {"id": 1, "name": "Mizar", "x": 0.25, "y": 0.58},    # Handle mid
                    {"id": 2, "name": "Alioth", "x": 0.40, "y": 0.52},   # Handle base
                    {"id": 3, "name": "Megrez", "x": 0.55, "y": 0.50},   # Bowl top-left
                    {"id": 4, "name": "Phecda", "x": 0.53, "y": 0.80},   # Bowl bottom-left
                    {"id": 5, "name": "Merak", "x": 0.82, "y": 0.78},    # Bowl bottom-right
                    {"id": 6, "name": "Dubhe", "x": 0.85, "y": 0.45}     # Bowl top-right (pointer star)
                ],
                "lines": [[0,1], [1,2], [2,3], [3,4], [4,5], [5,6], [6,3]]
            })
        },
        {
            "name": "Cassiopeia",
            "latin_name": "Cassiopeia (The Seated Queen)",
            "abbreviation": "Cas",
            "family": "Perseus Family",
            "brightest_star": "Shedar (Alpha Cassiopeiae)",
            "main_stars_count": 5,
            "description": "Forming a prominent 'W' or 'M' shape depending on orientation. Located in the northern sky opposite the Big Dipper.",
            "history_lore": "Represents the vain queen Cassiopeia in Greek mythology, boastful of her rivaled beauty.",
            "best_viewing_month": "November",
            "template_pattern": json.dumps({
                "stars": [
                    {"id": 0, "name": "Caph", "x": 0.10, "y": 0.30},
                    {"id": 1, "name": "Shedar", "x": 0.30, "y": 0.70},
                    {"id": 2, "name": "Gamma Cas", "x": 0.50, "y": 0.40},
                    {"id": 3, "name": "Ruchbah", "x": 0.72, "y": 0.80},
                    {"id": 4, "name": "Segin", "x": 0.90, "y": 0.35}
                ],
                "lines": [[0,1], [1,2], [2,3], [3,4]]
            })
        },
        {
            "name": "Cygnus",
            "latin_name": "Cygnus (The Swan / Northern Cross)",
            "abbreviation": "Cyg",
            "family": "Hercules Family",
            "brightest_star": "Deneb (Alpha Cygni)",
            "main_stars_count": 5,
            "description": "Known as the Northern Cross. Contains Deneb, one of the vertices of the Summer Triangle asterism.",
            "history_lore": "Associated with Orpheus turned into a swan upon his death, placed near his harp in the sky.",
            "best_viewing_month": "September",
            "template_pattern": json.dumps({
                "stars": [
                    {"id": 0, "name": "Deneb", "x": 0.50, "y": 0.10},    # Tail / Top of cross
                    {"id": 1, "name": "Sadr", "x": 0.50, "y": 0.45},     # Center of cross
                    {"id": 2, "name": "Albireo", "x": 0.50, "y": 0.90},  # Head / Bottom of cross
                    {"id": 3, "name": "Gienah", "x": 0.15, "y": 0.40},   # Left wing tip
                    {"id": 4, "name": "Fawaris", "x": 0.85, "y": 0.40}   # Right wing tip
                ],
                "lines": [[0,1], [1,2], [3,1], [1,4]]
            })
        },
        {
            "name": "Scorpius",
            "latin_name": "Scorpius (The Scorpion)",
            "abbreviation": "Sco",
            "family": "Zodiac Family",
            "brightest_star": "Antares (Alpha Scorpii)",
            "main_stars_count": 7,
            "description": "A prominent southern zodiac constellation with a distinctive hook-shaped stinger tail.",
            "history_lore": "Sent by Gaia or Artemis to sting and defeat Orion the Hunter after his arrogant boast.",
            "best_viewing_month": "July",
            "template_pattern": json.dumps({
                "stars": [
                    {"id": 0, "name": "Graffias", "x": 0.15, "y": 0.20},  # Head top
                    {"id": 1, "name": "Dschubba", "x": 0.20, "y": 0.35},  # Head mid
                    {"id": 2, "name": "Antares", "x": 0.35, "y": 0.45},   # Red Heart
                    {"id": 3, "name": "Wei", "x": 0.45, "y": 0.65},       # Body bend
                    {"id": 4, "name": "Sargas", "x": 0.55, "y": 0.85},    # Tail bottom
                    {"id": 5, "name": "Shaula", "x": 0.75, "y": 0.75},    # Stinger tip
                    {"id": 6, "name": "Lesath", "x": 0.80, "y": 0.65}     # Stinger end
                ],
                "lines": [[0,1], [1,2], [2,3], [3,4], [4,5], [5,6]]
            })
        },
        {
            "name": "Leo",
            "latin_name": "Leo (The Lion)",
            "abbreviation": "Leo",
            "family": "Zodiac Family",
            "brightest_star": "Regulus (Alpha Leonis)",
            "main_stars_count": 6,
            "description": "Famous zodiac constellation featuring a backward question-mark shape called the Sickle of Leo.",
            "history_lore": "Represents the Nemean Lion killed by Hercules as the first of his Twelve Labors.",
            "best_viewing_month": "April",
            "template_pattern": json.dumps({
                "stars": [
                    {"id": 0, "name": "Algieba", "x": 0.35, "y": 0.25},
                    {"id": 1, "name": "Adhafera", "x": 0.30, "y": 0.15},
                    {"id": 2, "name": "Rasalas", "x": 0.20, "y": 0.20},
                    {"id": 3, "name": "Regulus", "x": 0.45, "y": 0.55},
                    {"id": 4, "name": "Zosma", "x": 0.75, "y": 0.30},
                    {"id": 5, "name": "Denebola", "x": 0.90, "y": 0.45}
                ],
                "lines": [[2,1], [1,0], [0,3], [0,4], [4,5], [3,4]]
            })
        }
    ]

    for item in constellations_seed:
        cursor.execute("""
        INSERT OR REPLACE INTO constellations 
        (name, latin_name, abbreviation, family, brightest_star, main_stars_count, description, history_lore, best_viewing_month, template_pattern)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            item["name"], item["latin_name"], item["abbreviation"], item["family"],
            item["brightest_star"], item["main_stars_count"], item["description"],
            item["history_lore"], item["best_viewing_month"], item["template_pattern"]
        ))

    conn.commit()
    conn.close()
    print("Database schema created and initial constellations successfully seeded!")

if __name__ == "__main__":
    init_db()
