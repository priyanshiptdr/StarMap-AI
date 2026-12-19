import cv2
import numpy as np
import os
from typing import List, Dict, Any

def render_detection_output(
    bgr_img: np.ndarray,
    detected_stars: List[Dict[str, Any]],
    match_result: Dict[str, Any],
    output_filepath: str
) -> str:
    """
    DIP Step 4: Render visualization overlays on the processed night sky image.
    - Draws cyan circles around all detected stars.
    - Draws gold lines connecting matched constellation stars.
    - Draws constellation text badge and confidence score banner.
    - Saves output image to output_filepath.
    
    Returns saved filepath.
    """
    output_img = bgr_img.copy()
    h, w = output_img.shape[:2]

    # Colors (BGR format)
    CYAN = (255, 255, 0)
    GOLD = (0, 215, 255)
    BRIGHT_BLUE = (255, 120, 0)
    WHITE = (255, 255, 255)
    DARK_BG = (15, 15, 25)

    # 1. Draw glowing cyan circles around all detected stars
    for idx, star in enumerate(detected_stars):
        cx, cy = int(star["x"]), int(star["y"])
        radius = max(6, int(np.sqrt(star["area"]) * 1.5))
        
        # Outer glow ring
        cv2.circle(output_img, (cx, cy), radius + 3, CYAN, 1, cv2.LINE_AA)
        # Center dot
        cv2.circle(output_img, (cx, cy), 2, WHITE, -1, cv2.LINE_AA)

    # 2. If constellation matched, draw connection lines
    constellation_info = match_result.get("constellation_info")
    matched_indices = match_result.get("matched_star_indices", [])

    if constellation_info and matched_indices and len(detected_stars) >= len(matched_indices):
        template_pattern = constellation_info.get("template_pattern", {})
        lines = template_pattern.get("lines", [])
        
        matched_stars_subset = [detected_stars[i] for i in matched_indices if i < len(detected_stars)]
        
        # Draw constellation skeleton lines
        for line in lines:
            idx1, idx2 = line[0], line[1]
            if idx1 < len(matched_stars_subset) and idx2 < len(matched_stars_subset):
                p1 = (int(matched_stars_subset[idx1]["x"]), int(matched_stars_subset[idx1]["y"]))
                p2 = (int(matched_stars_subset[idx2]["x"]), int(matched_stars_subset[idx2]["y"]))
                
                # Draw glowing line
                cv2.line(output_img, p1, p2, BRIGHT_BLUE, 3, cv2.LINE_AA) # Shadow glow
                cv2.line(output_img, p1, p2, GOLD, 2, cv2.LINE_AA)        # Main gold line
                
        # Label constellation stars
        star_names = template_pattern.get("stars", [])
        for idx, star in enumerate(matched_stars_subset):
            cx, cy = int(star["x"]), int(star["y"])
            star_label = star_names[idx]["name"] if idx < len(star_names) else f"Star {idx+1}"
            
            # Highlight matched star centroid
            cv2.circle(output_img, (cx, cy), 8, GOLD, 2, cv2.LINE_AA)
            cv2.putText(output_img, star_label, (cx + 10, cy - 8),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.45, GOLD, 1, cv2.LINE_AA)

    # 3. Draw Top Information Banner
    banner_height = 60
    banner = np.zeros((banner_height, w, 3), dtype=np.uint8)
    banner[:] = DARK_BG

    c_name = match_result.get("constellation_name", "Unclassified Field")
    confidence = match_result.get("confidence_score", 0.0) * 100
    star_count = len(detected_stars)

    title_text = f"StarMap AI Detection: {c_name.upper()}"
    subtitle_text = f"Stars Detected: {star_count}  |  Confidence Score: {confidence:.1f}%"

    cv2.putText(banner, title_text, (15, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.65, GOLD, 2, cv2.LINE_AA)
    cv2.putText(banner, subtitle_text, (15, 48), cv2.FONT_HERSHEY_SIMPLEX, 0.45, WHITE, 1, cv2.LINE_AA)

    # Blend top banner onto output image
    output_img[0:banner_height, 0:w] = cv2.addWeighted(output_img[0:banner_height, 0:w], 0.3, banner, 0.7, 0)

    # Save output image
    os.makedirs(os.path.dirname(output_filepath), exist_ok=True)
    cv2.imwrite(output_filepath, output_img)
    return output_filepath
