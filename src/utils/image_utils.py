"""Image processing utilities."""
import cv2
import numpy as np
from typing import Tuple, Optional


def overlay_image_alpha(background: np.ndarray, overlay: np.ndarray, 
                        x: int, y: int, alpha: float = 1.0) -> np.ndarray:
    """
    Overlay an image with alpha channel onto a background image.
    
    Args:
        background: Background image (BGR)
        overlay: Overlay image with alpha channel (BGRA)
        x: X position (center)
        y: Y position (center)
        alpha: Additional alpha multiplier (0.0 to 1.0)
    
    Returns:
        Background with overlay applied
    """
    if overlay.shape[2] != 4:
        raise ValueError("Overlay image must have an alpha channel (BGRA)")
    
    overlay_height, overlay_width = overlay.shape[:2]
    
    # Calculate the region of interest
    x1 = max(0, x - overlay_width // 2)
    y1 = max(0, y - overlay_height // 2)
    x2 = min(background.shape[1], x + overlay_width // 2)
    y2 = min(background.shape[0], y + overlay_height // 2)
    
    # Calculate overlay crop if it goes beyond the background
    overlay_x1 = max(0, overlay_width // 2 - x)
    overlay_y1 = max(0, overlay_height // 2 - y)
    overlay_x2 = overlay_width - max(0, (x + overlay_width // 2) - background.shape[1])
    overlay_y2 = overlay_height - max(0, (y + overlay_height // 2) - background.shape[0])
    
    if x2 <= x1 or y2 <= y1:
        return background
    
    # Extract the region of interest
    roi = background[y1:y2, x1:x2]
    overlay_crop = overlay[overlay_y1:overlay_y2, overlay_x1:overlay_x2]
    
    # Ensure dimensions match
    if roi.shape[:2] != overlay_crop.shape[:2]:
        return background
    
    # Split overlay into color and alpha channels
    overlay_rgb = overlay_crop[:, :, :3]
    overlay_alpha = overlay_crop[:, :, 3:4] / 255.0 * alpha
    
    # Blend the images
    blended = roi * (1 - overlay_alpha) + overlay_rgb * overlay_alpha
    
    # Copy blended region back
    background_copy = background.copy()
    background_copy[y1:y2, x1:x2] = blended.astype(np.uint8)
    
    return background_copy


def rotate_image(image: np.ndarray, angle_degrees: float) -> np.ndarray:
    """
    Rotate an image around its center.
    
    Args:
        image: Input image
        angle_degrees: Rotation angle in degrees
    
    Returns:
        Rotated image
    """
    height, width = image.shape[:2]
    center = (width // 2, height // 2)
    
    rotation_matrix = cv2.getRotationMatrix2D(center, angle_degrees, 1.0)
    
    # Calculate new bounding dimensions
    abs_cos = abs(rotation_matrix[0, 0])
    abs_sin = abs(rotation_matrix[0, 1])
    new_width = int(height * abs_sin + width * abs_cos)
    new_height = int(height * abs_cos + width * abs_sin)
    
    # Adjust the rotation matrix to account for translation
    rotation_matrix[0, 2] += new_width / 2 - center[0]
    rotation_matrix[1, 2] += new_height / 2 - center[1]
    
    # Perform the rotation
    if image.shape[2] == 4:  # BGRA
        rotated = cv2.warpAffine(image, rotation_matrix, (new_width, new_height),
                                 flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT,
                                 borderValue=(0, 0, 0, 0))
    else:
        rotated = cv2.warpAffine(image, rotation_matrix, (new_width, new_height),
                                 flags=cv2.INTER_LINEAR)
    
    return rotated


def create_convex_hull_mask(points: np.ndarray, shape: Tuple[int, int]) -> np.ndarray:
    """
    Create a mask from convex hull of points.
    
    Args:
        points: Array of points (N, 2)
        shape: Image shape (height, width)
    
    Returns:
        Binary mask
    """
    mask = np.zeros(shape[:2], dtype=np.uint8)
    hull = cv2.convexHull(points)
    cv2.fillConvexPoly(mask, hull, 255)
    return mask


def smooth_landmarks(current: np.ndarray, previous: Optional[np.ndarray], 
                     alpha: float = 0.7) -> np.ndarray:
    """
    Apply exponential moving average smoothing to landmarks.
    
    Args:
        current: Current landmarks
        previous: Previous landmarks
        alpha: Smoothing factor (higher = less smoothing)
    
    Returns:
        Smoothed landmarks
    """
    if previous is None:
        return current
    return alpha * current + (1 - alpha) * previous


def resize_with_aspect_ratio(image: np.ndarray, target_width: int = None, 
                             target_height: int = None) -> np.ndarray:
    """
    Resize image maintaining aspect ratio.
    
    Args:
        image: Input image
        target_width: Target width (optional)
        target_height: Target height (optional)
    
    Returns:
        Resized image
    """
    height, width = image.shape[:2]
    
    if target_width is None and target_height is None:
        return image
    
    if target_width is None:
        aspect_ratio = target_height / height
        new_width = int(width * aspect_ratio)
        new_height = target_height
    elif target_height is None:
        aspect_ratio = target_width / width
        new_width = target_width
        new_height = int(height * aspect_ratio)
    else:
        new_width = target_width
        new_height = target_height
    
    return cv2.resize(image, (new_width, new_height), interpolation=cv2.INTER_LINEAR)
