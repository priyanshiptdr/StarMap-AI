import cv2
import numpy as np
import os
from typing import Tuple, List, Dict, Any

# Step 1: Read Image
def read_image(image_path: str) -> np.ndarray:
    """Step 1: Read image from filesystem using OpenCV."""
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image file not found at path: {image_path}")
    
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"OpenCV was unable to decode image at: {image_path}")
    return img

# Step 2: Resize Image
def resize_image(img: np.ndarray, max_dim: int = 1200) -> Tuple[np.ndarray, float]:
    """
    Step 2: Resize image to a standard maximum dimension while preserving aspect ratio.
    Returns: (resized_image, scale_factor)
    """
    h, w = img.shape[:2]
    if max(h, w) <= max_dim:
        return img.copy(), 1.0

    scale_factor = max_dim / float(max(h, w))
    new_w, new_h = int(w * scale_factor), int(h * scale_factor)
    resized = cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_AREA)
    return resized, scale_factor

# Step 3: Convert to Grayscale
def convert_to_grayscale(img: np.ndarray) -> np.ndarray:
    """Step 3: Convert BGR image to single-channel Grayscale."""
    if len(img.shape) == 2:
        return img
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Step 4: Gaussian Blur
def apply_gaussian_blur(gray_img: np.ndarray, kernel_size: Tuple[int, int] = (5, 5)) -> np.ndarray:
    """Step 4: Apply Gaussian Blur to suppress high-frequency digital camera sensor noise."""
    return cv2.GaussianBlur(gray_img, kernel_size, 0)

# Step 5: Contrast Enhancement
def enhance_contrast(gray_img: np.ndarray) -> np.ndarray:
    """
    Step 5: Contrast Enhancement using CLAHE (Contrast Limited Adaptive Histogram Equalization)
    and Morphological Top-Hat filtering to isolate stars from atmospheric light pollution.
    """
    # 1. CLAHE Adaptive Contrast Expansion
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    clahe_img = clahe.apply(gray_img)

    # 2. Morphological Top-Hat filter to extract bright localized peaks against dark sky background
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
    tophat_img = cv2.morphologyEx(clahe_img, cv2.MORPH_TOPHAT, kernel)
    
    # Combine original CLAHE with Top-Hat peaks for enhanced star visibility
    enhanced = cv2.addWeighted(clahe_img, 0.6, tophat_img, 0.4, 0)
    return enhanced

# Step 6: Thresholding
def apply_thresholding(enhanced_img: np.ndarray) -> np.ndarray:
    """
    Step 6: Binarize image using OTSU Thresholding combined with Adaptive Thresholding.
    Separates bright star candidate pixels (255) from dark sky background (0).
    """
    # OTSU Automatic Thresholding
    _, thresh_otsu = cv2.threshold(enhanced_img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    # Clean tiny noise specks with Morphological Opening
    kernel_open = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    cleaned_binary = cv2.morphologyEx(thresh_otsu, cv2.MORPH_OPEN, kernel_open)
    return cleaned_binary

# Step 7: Detect Stars (Contours & Spatial Moments)
def detect_stars(binary_mask: np.ndarray, gray_img: np.ndarray, min_area: float = 2.0, max_area: float = 900.0) -> List[Dict[str, Any]]:
    """
    Step 7: Detect star candidates using OpenCV Contour Analysis & Image Spatial Moments.
    Computes sub-pixel centroid coordinates (cX, cY), area, and peak pixel brightness.
    """
    contours, _ = cv2.findContours(binary_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    detected_stars = []
    h, w = gray_img.shape

    for cnt in contours:
        area = cv2.contourArea(cnt)
        if min_area <= area <= max_area:
            M = cv2.moments(cnt)
            if M["m00"] != 0:
                cX = float(M["m10"] / M["m00"])
                cY = float(M["m01"] / M["m00"])
                
                # Fetch peak brightness intensity at centroid
                ix, iy = min(int(cX), w - 1), min(int(cY), h - 1)
                brightness = float(gray_img[iy, ix])

                detected_stars.append({
                    "x": cX,
                    "y": cY,
                    "area": float(area),
                    "brightness": brightness,
                    "contour": cnt
                })

    # Sort stars by brightness descending (brightest stars first)
    detected_stars.sort(key=lambda s: (s["brightness"], s["area"]), reverse=True)
    return detected_stars

# Step 8: Mark Detected Stars
def mark_detected_stars(bgr_img: np.ndarray, detected_stars: List[Dict[str, Any]]) -> np.ndarray:
    """
    Step 8: Draw visual overlays marking detected stars.
    - Draws cyan glowing circles around star centroids.
    - Draws central white dots on sub-pixel centroids.
    - Adds star count badge banner at top of image.
    """
    marked_img = bgr_img.copy()
    h, w = marked_img.shape[:2]

    CYAN = (255, 255, 0)
    GOLD = (0, 215, 255)
    WHITE = (255, 255, 255)
    DARK_BANNER = (15, 15, 25)

    for idx, star in enumerate(detected_stars):
        cx, cy = int(star["x"]), int(star["y"])
        radius = max(6, int(np.sqrt(star["area"]) * 1.6))
        
        # Draw outer cyan target ring
        cv2.circle(marked_img, (cx, cy), radius, CYAN, 1, cv2.LINE_AA)
        # Draw center white centroid point
        cv2.circle(marked_img, (cx, cy), 2, WHITE, -1, cv2.LINE_AA)

        # Label top 10 brightest stars
        if idx < 10:
            cv2.putText(marked_img, f"S{idx+1}", (cx + radius + 4, cy + 4),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.4, GOLD, 1, cv2.LINE_AA)

    # Top Annotation Banner
    banner_h = 50
    banner = np.zeros((banner_h, w, 3), dtype=np.uint8)
    banner[:] = DARK_BANNER
    
    text = f"StarMap AI — OpenCV DIP Star Detector: {len(detected_stars)} Stars Extracted"
    cv2.putText(banner, text, (15, 32), cv2.FONT_HERSHEY_SIMPLEX, 0.6, GOLD, 2, cv2.LINE_AA)
    
    # Overlay banner at top of image
    marked_img[0:banner_h, 0:w] = cv2.addWeighted(marked_img[0:banner_h, 0:w], 0.2, banner, 0.8, 0)

    return marked_img

# Modular End-to-End Pipeline Function
def process_night_sky_image(input_filepath: str, output_filepath: str) -> Tuple[np.ndarray, List[Dict[str, Any]], str]:
    """
    Executes complete 8-step DIP pipeline:
    1. Read -> 2. Resize -> 3. Grayscale -> 4. Gaussian Blur ->
    5. Contrast Enhancement -> 6. Thresholding -> 7. Detect Stars -> 8. Mark Stars
    
    Saves processed image to output_filepath and returns (processed_img, detected_stars, output_filepath).
    """
    # 1. Read Image
    raw_img = read_image(input_filepath)
    
    # 2. Resize Image
    resized_img, scale_factor = resize_image(raw_img, max_dim=1200)
    
    # 3. Convert to Grayscale
    gray_img = convert_to_grayscale(resized_img)
    
    # 4. Gaussian Blur
    blurred_img = apply_gaussian_blur(gray_img, kernel_size=(5, 5))
    
    # 5. Contrast Enhancement (CLAHE + Top-Hat)
    enhanced_img = enhance_contrast(blurred_img)
    
    # 6. Thresholding (OTSU)
    binary_mask = apply_thresholding(enhanced_img)
    
    # 7. Detect Stars (Contours & Moments)
    stars = detect_stars(binary_mask, gray_img)
    
    # 8. Mark Detected Stars
    processed_img = mark_detected_stars(resized_img, stars)
    
    # Save output processed image
    os.makedirs(os.path.dirname(output_filepath), exist_ok=True)
    cv2.imwrite(output_filepath, processed_img)
    
    return processed_img, stars, output_filepath
