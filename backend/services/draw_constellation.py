import cv2
import numpy as np
import os
from typing import List, Dict, Any, Tuple

# Constellation Line Connection Maps (Indices connecting key stars)
CONSTELLATION_LINE_MAPS = {
    "Orion": [
        (0, 1), # Betelgeuse -> Bellatrix (Shoulders)
        (0, 2), # Betelgeuse -> Alnitak
        (1, 4), # Bellatrix -> Mintaka
        (2, 3), # Alnitak -> Alnilam (Belt)
        (3, 4), # Alnilam -> Mintaka (Belt)
        (2, 5), # Alnitak -> Saiph (Knee left)
        (4, 6)  # Mintaka -> Rigel (Knee right)
    ],
    "Ursa Major": [
        (0, 1), # Alkaid -> Mizar (Handle)
        (1, 2), # Mizar -> Alioth (Handle)
        (2, 3), # Alioth -> Megrez (Bowl joint)
        (3, 4), # Megrez -> Phecda (Bowl side left)
        (4, 5), # Phecda -> Merak (Bowl bottom)
        (5, 6), # Merak -> Dubhe (Bowl side right)
        (6, 3)  # Dubhe -> Megrez (Bowl top)
    ],
    "Cassiopeia": [
        (0, 1), # Caph -> Shedar
        (1, 2), # Shedar -> Gamma Cas
        (2, 3), # Gamma Cas -> Ruchbah
        (3, 4)  # Ruchbah -> Segin ('W' shape)
    ],
    "Leo": [
        (2, 1), # Rasalas -> Adhafera
        (1, 0), # Adhafera -> Algieba
        (0, 3), # Algieba -> Regulus (Sickle)
        (0, 4), # Algieba -> Zosma (Back)
        (4, 5), # Zosma -> Denebola (Tail)
        (3, 4)  # Regulus -> Zosma (Body)
    ],
    "Scorpius": [
        (0, 1), # Graffias -> Dschubba
        (1, 2), # Dschubba -> Antares (Heart)
        (2, 3), # Antares -> Wei
        (3, 4), # Wei -> Sargas (Curve)
        (4, 5), # Sargas -> Shaula (Stinger)
        (5, 6)  # Shaula -> Lesath (Tail tip)
    ]
}

def draw_detected_stars(image: np.ndarray, stars: List[Dict[str, Any]]) -> np.ndarray:
    """
    Draws cyan target circles around all detected star centroids.
    """
    img = image.copy()
    CYAN = (255, 255, 0)
    WHITE = (255, 255, 255)

    for star in stars:
        cx, cy = int(star["x"]), int(star["y"])
        area = star.get("area", 10.0)
        radius = max(6, int(np.sqrt(area) * 1.5))

        # Outer glowing cyan circle
        cv2.circle(img, (cx, cy), radius, CYAN, 1, cv2.LINE_AA)
        # Inner white centroid dot
        cv2.circle(img, (cx, cy), 2, WHITE, -1, cv2.LINE_AA)

    return img

def connect_constellation_lines(image: np.ndarray, stars: List[Dict[str, Any]], constellation_name: str) -> np.ndarray:
    """
    Connects detected star centroids using glowing gold lines according to the recognized constellation pattern.
    """
    img = image.copy()
    GOLD = (0, 215, 255)
    GLOW_BLUE = (255, 120, 0)

    line_indices = CONSTELLATION_LINE_MAPS.get(constellation_name, [])
    if not line_indices or len(stars) < 2:
        # Fallback: connect adjacent star centroids sequentially if not explicitly mapped
        for i in range(len(stars) - 1):
            p1 = (int(stars[i]["x"]), int(stars[i]["y"]))
            p2 = (int(stars[i+1]["x"]), int(stars[i+1]["y"]))
            cv2.line(img, p1, p2, GLOW_BLUE, 3, cv2.LINE_AA)
            cv2.line(img, p1, p2, GOLD, 2, cv2.LINE_AA)
        return img

    for idx1, idx2 in line_indices:
        if idx1 < len(stars) and idx2 < len(stars):
            p1 = (int(stars[idx1]["x"]), int(stars[idx1]["y"]))
            p2 = (int(stars[idx2]["x"]), int(stars[idx2]["y"]))

            # Draw glowing line shadow
            cv2.line(img, p1, p2, GLOW_BLUE, 3, cv2.LINE_AA)
            # Draw main gold constellation line
            cv2.line(img, p1, p2, GOLD, 2, cv2.LINE_AA)

    return img

def display_constellation_banner(image: np.ndarray, constellation_name: str, confidence_score: float, star_count: int) -> np.ndarray:
    """
    Renders a styled header banner above the night sky image displaying the constellation name,
    confidence score %, and total stars detected.
    """
    h, w = image.shape[:2]
    banner_height = 60
    
    # Expand top canvas to hold banner header if needed
    canvas = np.zeros((h + banner_height, w, 3), dtype=np.uint8)
    DARK_BG = (15, 15, 25)
    GOLD = (0, 215, 255)
    WHITE = (255, 255, 255)

    # Fill banner
    canvas[0:banner_height, 0:w] = DARK_BG
    # Copy main image below banner
    canvas[banner_height:, 0:w] = image

    conf_pct = confidence_score * 100 if confidence_score <= 1.0 else confidence_score

    title = f"CONSTELLATION DETECTED: {constellation_name.upper()}"
    subtitle = f"Match Confidence: {conf_pct:.1f}%  |  Extracted Stars: {star_count}"

    cv2.putText(canvas, title, (15, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.65, GOLD, 2, cv2.LINE_AA)
    cv2.putText(canvas, subtitle, (15, 48), cv2.FONT_HERSHEY_SIMPLEX, 0.45, WHITE, 1, cv2.LINE_AA)

    return canvas

def draw_constellation_visualization(
    image: np.ndarray,
    stars: List[Dict[str, Any]],
    constellation_name: str,
    confidence_score: float,
    output_filepath: str
) -> Tuple[np.ndarray, str]:
    """
    Executes full constellation visualization pipeline:
    1. Draws detected star circles
    2. Connects constellation lines
    3. Displays constellation title header banner above image
    4. Saves output image and returns (processed_image, output_filepath)
    """
    # 1. Draw detected star centroids
    img_stars = draw_detected_stars(image, stars)

    # 2. Connect constellation lines
    img_lines = connect_constellation_lines(img_stars, stars, constellation_name)

    # 3. Add header banner above image
    final_img = display_constellation_banner(img_lines, constellation_name, confidence_score, len(stars))

    # 4. Save processed image to disk
    os.makedirs(os.path.dirname(output_filepath), exist_ok=True)
    cv2.imwrite(output_filepath, final_img)

    return final_img, output_filepath
