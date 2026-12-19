import cv2
import numpy as np
from typing import Tuple

def preprocess_image(image_path: str, max_size: int = 1200) -> Tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    """
    DIP Step 1: Preprocess raw night sky image.
    - Resizes image if larger than max_size while preserving aspect ratio.
    - Converts to Grayscale.
    - Applies Gaussian Blur noise reduction.
    - Applies Adaptive/OTSU Thresholding to binarize stars against sky background.
    - Performs Morphological Opening to clean small background noise.
    
    Returns: (original_bgr, grayscale, binary_threshold, scale_factor)
    """
    # Load original image
    bgr_img = cv2.imread(image_path)
    if bgr_img is None:
        raise ValueError(f"Unable to read image file at {image_path}")

    h, w = bgr_img.shape[:2]
    scale_factor = 1.0
    
    # Resize if image dimension exceeds max_size for uniform DIP performance
    if max(h, w) > max_size:
        scale_factor = max_size / float(max(h, w))
        new_w, new_h = int(w * scale_factor), int(h * scale_factor)
        bgr_img = cv2.resize(bgr_img, (new_w, new_h), interpolation=cv2.INTER_AREA)

    # 1. Grayscale Conversion
    gray = cv2.cvtColor(bgr_img, cv2.COLOR_BGR2GRAY)

    # 2. Gaussian Blur (Noise Reduction)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # 3. OTSU Thresholding combined with Adaptive Thresholding to extract bright stars
    # We use OTSU threshold to find the optimal global light barrier
    _, thresh_otsu = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    # Top-hat morphological transformation to highlight bright spots against variable background light pollution
    kernel_tophat = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
    tophat = cv2.morphologyEx(gray, cv2.MORPH_TOPHAT, kernel_tophat)
    _, thresh_tophat = cv2.threshold(tophat, 40, 255, cv2.THRESH_BINARY)

    # Combine both binary masks
    combined_binary = cv2.bitwise_or(thresh_otsu, thresh_tophat)

    # 4. Morphological Opening (Remove tiny isolated noise pixels)
    kernel_open = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    cleaned_binary = cv2.morphologyEx(combined_binary, cv2.MORPH_OPEN, kernel_open)

    return bgr_img, gray, cleaned_binary, scale_factor
