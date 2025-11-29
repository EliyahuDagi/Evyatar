"""Face replacement effects."""
import cv2
import numpy as np
from typing import Optional, Tuple
from src.utils.image_utils import create_convex_hull_mask


class FaceReplacer:
    """Replace detected faces with images."""
    
    def __init__(self):
        """Initialize face replacer."""
        self.replacement_images = {}
        self.current_replacement = None
    
    def load_replacement_image(self, name: str, image_path: str):
        """
        Load a replacement image.
        
        Args:
            name: Name identifier for the replacement
            image_path: Path to the image file
        """
        image = cv2.imread(image_path, cv2.IMREAD_UNCHANGED)
        
        if image is None:
            raise FileNotFoundError(f"Could not load image: {image_path}")
        
        # Convert to BGRA if needed
        if image.shape[2] == 3:
            image = cv2.cvtColor(image, cv2.COLOR_BGR2BGRA)
        
        self.replacement_images[name] = image
    
    def set_replacement(self, name: Optional[str]):
        """
        Set the current replacement.
        
        Args:
            name: Name of the replacement to use, or None to disable
        """
        self.current_replacement = name
    
    def replace_face(self, frame: np.ndarray, face_landmarks: np.ndarray,
                    face_oval_points: np.ndarray) -> np.ndarray:
        """
        Replace face with current replacement image.
        
        Args:
            frame: Input frame
            face_landmarks: Face landmarks array
            face_oval_points: Points forming face oval
        
        Returns:
            Frame with face replaced
        """
        if self.current_replacement is None:
            return frame
        
        if self.current_replacement not in self.replacement_images:
            return frame
        
        replacement_img = self.replacement_images[self.current_replacement]
        
        # Get face bounding box
        x_min = int(np.min(face_oval_points[:, 0]))
        x_max = int(np.max(face_oval_points[:, 0]))
        y_min = int(np.min(face_oval_points[:, 1]))
        y_max = int(np.max(face_oval_points[:, 1]))
        
        face_width = x_max - x_min
        face_height = y_max - y_min
        
        if face_width <= 0 or face_height <= 0:
            return frame
        
        # Resize replacement image to face size
        replacement_resized = cv2.resize(replacement_img, (face_width, face_height))
        
        # Create mask from face oval
        mask = create_convex_hull_mask(face_oval_points, frame.shape)
        
        # Crop mask to face region
        mask_roi = mask[y_min:y_max, x_min:x_max]
        
        # Apply Gaussian blur to mask edges for smooth blending
        mask_roi_blurred = cv2.GaussianBlur(mask_roi, (21, 21), 11)
        mask_normalized = mask_roi_blurred.astype(float) / 255.0
        
        # Extract alpha channel from replacement
        if replacement_resized.shape[2] == 4:
            replacement_alpha = replacement_resized[:, :, 3].astype(float) / 255.0
            replacement_rgb = replacement_resized[:, :, :3]
            
            # Combine with mask
            final_alpha = mask_normalized * replacement_alpha
        else:
            replacement_rgb = replacement_resized
            final_alpha = mask_normalized
        
        # Ensure dimensions match
        if final_alpha.shape != mask_roi.shape:
            return frame
        
        # Blend with original frame
        result = frame.copy()
        roi = result[y_min:y_max, x_min:x_max]
        
        if roi.shape[:2] != replacement_rgb.shape[:2]:
            return frame
        
        final_alpha_3ch = final_alpha[:, :, np.newaxis]
        blended = (roi * (1 - final_alpha_3ch * 0.85) + 
                  replacement_rgb * final_alpha_3ch * 0.85).astype(np.uint8)
        
        result[y_min:y_max, x_min:x_max] = blended
        
        return result
    
    def get_available_replacements(self):
        """
        Get list of available replacement names.
        
        Returns:
            List of replacement names
        """
        return list(self.replacement_images.keys())
    
    def is_active(self) -> bool:
        """
        Check if replacement is active.
        
        Returns:
            True if replacement is active
        """
        return self.current_replacement is not None
