"""Hand detection and segmentation using MediaPipe."""
import cv2
import mediapipe as mp
import numpy as np
from typing import Optional, List, Tuple


class HandDetector:
    """Hand detection and landmark tracking using MediaPipe Hands."""
    
    def __init__(self, max_num_hands: int = 1,
                 model_complexity: int = 0,
                 min_detection_confidence: float = 0.5,
                 min_tracking_confidence: float = 0.5):
        """
        Initialize hand detector.
        
        Args:
            max_num_hands: Maximum number of hands to detect
            model_complexity: Model complexity (0=lite, 1=full)
            min_detection_confidence: Minimum confidence for detection
            min_tracking_confidence: Minimum confidence for tracking
        """
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=max_num_hands,
            model_complexity=model_complexity,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence
        )
    
    def detect(self, frame: np.ndarray) -> Optional[np.ndarray]:
        """
        Detect hand landmarks in frame.
        
        Args:
            frame: Input frame (BGR)
        
        Returns:
            Array of landmarks (21, 2) or None if no hand detected
        """
        # Convert BGR to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process frame
        results = self.hands.process(rgb_frame)
        
        if not results.multi_hand_landmarks:
            return None
        
        # Get first hand landmarks
        hand_landmarks = results.multi_hand_landmarks[0]
        
        # Convert to numpy array
        height, width = frame.shape[:2]
        landmarks = np.array([
            [int(landmark.x * width), int(landmark.y * height)]
            for landmark in hand_landmarks.landmark
        ])
        
        return landmarks
    
    def create_hand_mask(self, frame: np.ndarray, landmarks: np.ndarray) -> np.ndarray:
        """
        Create segmentation mask for hand.
        
        Args:
            frame: Input frame
            landmarks: Hand landmarks array
        
        Returns:
            Binary mask
        """
        # Create mask
        mask = np.zeros(frame.shape[:2], dtype=np.uint8)
        
        # Create convex hull from landmarks
        hull = cv2.convexHull(landmarks)
        cv2.fillConvexPoly(mask, hull, 255)
        
        return mask
    
    def draw_hand_contour(self, frame: np.ndarray, landmarks: np.ndarray,
                         color: Tuple[int, int, int] = (0, 255, 0),
                         thickness: int = 3) -> np.ndarray:
        """
        Draw colorful contour around hand.
        
        Args:
            frame: Input frame
            landmarks: Hand landmarks array
            color: Contour color (BGR)
            thickness: Line thickness
        
        Returns:
            Frame with contour drawn
        """
        result = frame.copy()
        
        # Create convex hull
        hull = cv2.convexHull(landmarks)
        
        # Draw contour
        cv2.drawContours(result, [hull], 0, color, thickness)
        
        return result
    
    def apply_hand_effect(self, frame: np.ndarray, landmarks: np.ndarray,
                         effect: str = "glow") -> np.ndarray:
        """
        Apply visual effect to hand region.
        
        Args:
            frame: Input frame
            landmarks: Hand landmarks array
            effect: Effect type ("glow", "color", "rainbow")
        
        Returns:
            Frame with effect applied
        """
        result = frame.copy()
        mask = self.create_hand_mask(frame, landmarks)
        
        if effect == "glow":
            # Create glow effect
            colored = np.zeros_like(frame)
            colored[:, :] = [0, 255, 255]  # Yellow glow
            
            # Blur the mask for smooth glow
            mask_blurred = cv2.GaussianBlur(mask, (51, 51), 0)
            mask_normalized = mask_blurred.astype(float) / 255.0
            
            # Blend
            for i in range(3):
                result[:, :, i] = (result[:, :, i] * (1 - mask_normalized * 0.5) + 
                                  colored[:, :, i] * mask_normalized * 0.5).astype(np.uint8)
        
        elif effect == "color":
            # Change hand color
            colored = np.zeros_like(frame)
            colored[:, :] = [255, 0, 255]  # Magenta
            
            mask_normalized = mask.astype(float) / 255.0
            mask_normalized = mask_normalized[:, :, np.newaxis]
            
            result = (result * (1 - mask_normalized * 0.6) + 
                     colored * mask_normalized * 0.6).astype(np.uint8)
        
        elif effect == "rainbow":
            # Rainbow color effect based on position
            colored = np.zeros_like(frame)
            height, width = frame.shape[:2]
            
            for y in range(height):
                hue = int((y / height) * 180)  # HSV hue range 0-180
                color_bgr = cv2.cvtColor(np.uint8([[[hue, 255, 255]]]), cv2.COLOR_HSV2BGR)[0][0]
                colored[y, :] = color_bgr
            
            mask_normalized = mask.astype(float) / 255.0
            mask_normalized = mask_normalized[:, :, np.newaxis]
            
            result = (result * (1 - mask_normalized * 0.7) + 
                     colored * mask_normalized * 0.7).astype(np.uint8)
        
        # Draw contour for clear boundary
        result = self.draw_hand_contour(result, landmarks, (255, 255, 0), 2)
        
        return result
    
    def get_hand_bbox(self, landmarks: np.ndarray) -> Tuple[int, int, int, int]:
        """
        Get bounding box from landmarks.
        
        Args:
            landmarks: Hand landmarks array
        
        Returns:
            Tuple of (x, y, width, height)
        """
        x_min = np.min(landmarks[:, 0])
        x_max = np.max(landmarks[:, 0])
        y_min = np.min(landmarks[:, 1])
        y_max = np.max(landmarks[:, 1])
        
        return int(x_min), int(y_min), int(x_max - x_min), int(y_max - y_min)
    
    def close(self):
        """Release resources."""
        self.hands.close()
