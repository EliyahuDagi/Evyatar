"""Face accessories like glasses, hats, etc."""
import cv2
import numpy as np
from typing import Dict, Optional, Tuple
from src.utils.image_utils import overlay_image_alpha, rotate_image


class Accessories:
    """Overlay accessories on faces."""
    
    def __init__(self):
        """Initialize accessories manager."""
        self.accessory_images = {}
        self.active_accessories = set()
    
    def load_accessory(self, name: str, image_path: str, 
                       accessory_type: str = "glasses"):
        """
        Load an accessory image.
        
        Args:
            name: Name identifier for the accessory
            image_path: Path to the image file
            accessory_type: Type of accessory (glasses, hat, nose, etc.)
        """
        image = cv2.imread(image_path, cv2.IMREAD_UNCHANGED)
        
        if image is None:
            raise FileNotFoundError(f"Could not load image: {image_path}")
        
        # Convert to BGRA if needed
        if image.shape[2] == 3:
            image = cv2.cvtColor(image, cv2.COLOR_BGR2BGRA)
        
        self.accessory_images[name] = {
            "image": image,
            "type": accessory_type
        }
    
    def toggle_accessory(self, name: str):
        """
        Toggle an accessory on/off.
        
        Args:
            name: Name of the accessory
        """
        if name in self.active_accessories:
            self.active_accessories.remove(name)
        else:
            self.active_accessories.add(name)
    
    def set_accessory(self, name: str, active: bool):
        """
        Set accessory active state.
        
        Args:
            name: Name of the accessory
            active: Whether to activate or deactivate
        """
        if active:
            self.active_accessories.add(name)
        else:
            self.active_accessories.discard(name)
    
    def clear_all(self):
        """Clear all active accessories."""
        self.active_accessories.clear()
    
    def apply_accessories(self, frame: np.ndarray, face_landmarks: np.ndarray,
                         left_eye: Tuple[int, int], right_eye: Tuple[int, int],
                         forehead: Tuple[int, int], nose: Tuple[int, int],
                         face_angle: float, eye_distance: float) -> np.ndarray:
        """
        Apply all active accessories to frame.
        
        Args:
            frame: Input frame
            face_landmarks: Face landmarks array
            left_eye: Left eye position
            right_eye: Right eye position
            forehead: Forehead position
            nose: Nose position
            face_angle: Face rotation angle
            eye_distance: Distance between eyes
        
        Returns:
            Frame with accessories applied
        """
        result = frame.copy()
        
        for accessory_name in self.active_accessories:
            if accessory_name not in self.accessory_images:
                continue
            
            accessory_data = self.accessory_images[accessory_name]
            accessory_img = accessory_data["image"]
            accessory_type = accessory_data["type"]
            
            if accessory_type == "glasses":
                result = self._apply_glasses(result, accessory_img, left_eye, 
                                             right_eye, face_angle, eye_distance)
            
            elif accessory_type == "hat":
                result = self._apply_hat(result, accessory_img, forehead, 
                                        face_angle, eye_distance)
            
            elif accessory_type == "nose":
                result = self._apply_nose(result, accessory_img, nose, 
                                         face_angle, eye_distance)
        
        return result
    
    def _apply_glasses(self, frame: np.ndarray, glasses_img: np.ndarray,
                      left_eye: Tuple[int, int], right_eye: Tuple[int, int],
                      face_angle: float, eye_distance: float) -> np.ndarray:
        """Apply glasses accessory."""
        # Calculate glasses width based on eye distance
        glasses_width = int(eye_distance * 2.5)
        
        # Maintain aspect ratio
        aspect_ratio = glasses_img.shape[0] / glasses_img.shape[1]
        glasses_height = int(glasses_width * aspect_ratio)
        
        # Resize glasses
        glasses_resized = cv2.resize(glasses_img, (glasses_width, glasses_height))
        
        # Rotate glasses to match face angle
        glasses_rotated = rotate_image(glasses_resized, face_angle)
        
        # Calculate center position (between eyes)
        center_x = (left_eye[0] + right_eye[0]) // 2
        center_y = (left_eye[1] + right_eye[1]) // 2
        
        # Apply overlay
        result = overlay_image_alpha(frame, glasses_rotated, center_x, center_y)
        
        return result
    
    def _apply_hat(self, frame: np.ndarray, hat_img: np.ndarray,
                  forehead: Tuple[int, int], face_angle: float, 
                  eye_distance: float) -> np.ndarray:
        """Apply hat accessory."""
        # Calculate hat width based on eye distance
        hat_width = int(eye_distance * 3.0)
        
        # Maintain aspect ratio
        aspect_ratio = hat_img.shape[0] / hat_img.shape[1]
        hat_height = int(hat_width * aspect_ratio)
        
        # Resize hat
        hat_resized = cv2.resize(hat_img, (hat_width, hat_height))
        
        # Rotate hat to match face angle
        hat_rotated = rotate_image(hat_resized, face_angle)
        
        # Position above forehead
        center_x = forehead[0]
        center_y = forehead[1] - int(eye_distance * 0.8)
        
        # Apply overlay
        result = overlay_image_alpha(frame, hat_rotated, center_x, center_y)
        
        return result
    
    def _apply_nose(self, frame: np.ndarray, nose_img: np.ndarray,
                   nose: Tuple[int, int], face_angle: float, 
                   eye_distance: float) -> np.ndarray:
        """Apply nose accessory."""
        # Calculate nose accessory size based on eye distance
        nose_width = int(eye_distance * 0.8)
        
        # Maintain aspect ratio
        aspect_ratio = nose_img.shape[0] / nose_img.shape[1]
        nose_height = int(nose_width * aspect_ratio)
        
        # Resize nose accessory
        nose_resized = cv2.resize(nose_img, (nose_width, nose_height))
        
        # Rotate to match face angle
        nose_rotated = rotate_image(nose_resized, face_angle)
        
        # Apply overlay at nose position
        result = overlay_image_alpha(frame, nose_rotated, nose[0], nose[1])
        
        return result
    
    def get_available_accessories(self):
        """
        Get list of available accessory names.
        
        Returns:
            List of accessory names
        """
        return list(self.accessory_images.keys())
    
    def is_active(self, name: str) -> bool:
        """
        Check if an accessory is active.
        
        Args:
            name: Accessory name
        
        Returns:
            True if active
        """
        return name in self.active_accessories
