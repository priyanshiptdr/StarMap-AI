import cv2
import numpy as np
from typing import List, Dict, Any
from app.core.config import STAR_MIN_AREA, STAR_MAX_AREA

def detect_stars(binary_mask: np.ndarray, gray_img: np.ndarray) -> List[Dict[str, Any]]:
    """
    DIP Step 2: Extract star centroids and properties using OpenCV Contour Detection & Image Moments.
    
    Returns a sorted list of detected stars (sorted by brightness/area descending).
    Each star dict contains:
    - 'x': float centroid X
    - 'y': float centroid Y
    - 'area': float pixel area
    - 'brightness': float intensity value (0..255)
    """
    contours, _ = cv2.findContours(binary_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    stars = []
    h, w = gray_img.shape
    
    for cnt in contours:
        area = cv2.contourArea(cnt)
        
        # Filter by reasonable star area bounds
        if STAR_MIN_AREA <= area <= STAR_MAX_AREA:
            # Compute image spatial moments for sub-pixel centroid precision
            M = cv2.moments(cnt)
            if M["m00"] != 0:
                cX = float(M["m10"] / M["m00"])
                cY = float(M["m01"] / M["m00"])
                
                # Get peak brightness intensity at centroid location
                ix, iy = min(int(cX), w - 1), min(int(cY), h - 1)
                brightness = float(gray_img[iy, ix])
                
                stars.append({
                    "x": cX,
                    "y": cY,
                    "area": float(area),
                    "brightness": brightness,
                    "contour": cnt
                })
                
    # Sort stars by brightness and area descending (brightest stars first)
    stars.sort(key=lambda s: (s["brightness"], s["area"]), reverse=True)
    return stars
