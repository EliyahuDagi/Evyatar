"""Face detection and tracking using MediaPipe."""
import cv2
import mediapipe as mp
import numpy as np
from typing import Optional, List, Tuple


class FaceDetector:
    """Face detection and landmark tracking using MediaPipe Face Mesh."""
    
    def __init__(self, max_num_faces: int = 1, 
                 min_detection_confidence: float = 0.5,
                 min_tracking_confidence: float = 0.5,
                 refine_landmarks: bool = False):
        """
        Initialize face detector.
        
        Args:
            max_num_faces: Maximum number of faces to detect
            min_detection_confidence: Minimum confidence for detection
            min_tracking_confidence: Minimum confidence for tracking
            refine_landmarks: Whether to refine landmarks (iris, etc.)
        """
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=max_num_faces,
            refine_landmarks=refine_landmarks,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
            static_image_mode=False
        )
        
        self.previous_landmarks = None
    
    def detect(self, frame: np.ndarray) -> Optional[np.ndarray]:
        """
        Detect face landmarks in frame.
        
        Args:
            frame: Input frame (BGR)
        
        Returns:
            Array of landmarks (468, 2) or None if no face detected
        """
        # Convert BGR to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process frame
        results = self.face_mesh.process(rgb_frame)
        
        if not results.multi_face_landmarks:
            return None
        
        # Get first face landmarks
        face_landmarks = results.multi_face_landmarks[0]
        
        # Convert to numpy array
        height, width = frame.shape[:2]
        landmarks = np.array([
            [int(landmark.x * width), int(landmark.y * height)]
            for landmark in face_landmarks.landmark
        ])
        
        # Store for smoothing
        self.previous_landmarks = landmarks
        
        return landmarks
    
    def get_face_bbox(self, landmarks: np.ndarray) -> Tuple[int, int, int, int]:
        """
        Get bounding box from landmarks.
        
        Args:
            landmarks: Face landmarks array
        
        Returns:
            Tuple of (x, y, width, height)
        """
        x_min = np.min(landmarks[:, 0])
        x_max = np.max(landmarks[:, 0])
        y_min = np.min(landmarks[:, 1])
        y_max = np.max(landmarks[:, 1])
        
        return int(x_min), int(y_min), int(x_max - x_min), int(y_max - y_min)
    
    def get_face_center(self, landmarks: np.ndarray) -> Tuple[int, int]:
        """
        Get center point of face.
        
        Args:
            landmarks: Face landmarks array
        
        Returns:
            Tuple of (x, y)
        """
        center_x = int(np.mean(landmarks[:, 0]))
        center_y = int(np.mean(landmarks[:, 1]))
        return center_x, center_y
    
    def get_eye_positions(self, landmarks: np.ndarray) -> Tuple[Tuple[int, int], Tuple[int, int]]:
        """
        Get left and right eye positions.
        
        Args:
            landmarks: Face landmarks array
        
        Returns:
            Tuple of ((left_eye_x, left_eye_y), (right_eye_x, right_eye_y))
        """
        # MediaPipe landmark indices for eyes
        left_eye_idx = 33
        right_eye_idx = 263
        
        left_eye = tuple(landmarks[left_eye_idx].astype(int))
        right_eye = tuple(landmarks[right_eye_idx].astype(int))
        
        return left_eye, right_eye
    
    def get_eye_distance(self, landmarks: np.ndarray) -> float:
        """
        Get distance between eyes.
        
        Args:
            landmarks: Face landmarks array
        
        Returns:
            Distance in pixels
        """
        left_eye, right_eye = self.get_eye_positions(landmarks)
        distance = np.linalg.norm(np.array(left_eye) - np.array(right_eye))
        return float(distance)
    
    def get_face_angle(self, landmarks: np.ndarray) -> float:
        """
        Get face rotation angle based on eye positions.
        
        Args:
            landmarks: Face landmarks array
        
        Returns:
            Angle in degrees
        """
        left_eye, right_eye = self.get_eye_positions(landmarks)
        
        dx = right_eye[0] - left_eye[0]
        dy = right_eye[1] - left_eye[1]
        
        angle_rad = np.arctan2(dy, dx)
        angle_deg = np.degrees(angle_rad)
        
        return float(angle_deg)
    
    def get_forehead_position(self, landmarks: np.ndarray) -> Tuple[int, int]:
        """
        Get forehead position for accessories like hats.
        
        Args:
            landmarks: Face landmarks array
        
        Returns:
            Tuple of (x, y)
        """
        # Top of forehead landmarks
        forehead_idx = 10
        return tuple(landmarks[forehead_idx].astype(int))
    
    def get_nose_position(self, landmarks: np.ndarray) -> Tuple[int, int]:
        """
        Get nose tip position.
        
        Args:
            landmarks: Face landmarks array
        
        Returns:
            Tuple of (x, y)
        """
        nose_idx = 1
        return tuple(landmarks[nose_idx].astype(int))
    
    def get_face_oval_points(self, landmarks: np.ndarray) -> np.ndarray:
        """
        Get points forming the face oval contour.
        
        Args:
            landmarks: Face landmarks array
        
        Returns:
            Array of contour points
        """
        # MediaPipe face oval landmark indices
        face_oval_indices = [
            10, 338, 297, 332, 284, 251, 389, 356, 454, 323, 361, 288,
            397, 365, 379, 378, 400, 377, 152, 148, 176, 149, 150, 136,
            172, 58, 132, 93, 234, 127, 162, 21, 54, 103, 67, 109
        ]
        
        oval_points = landmarks[face_oval_indices]
        return oval_points
    
    def close(self):
        """Release resources."""
        self.face_mesh.close()
