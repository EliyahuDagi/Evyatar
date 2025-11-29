"""Main application entry point for Face Fun Computer Vision Demo."""
import sys
import cv2
import numpy as np
from datetime import datetime
from pathlib import Path
from PyQt5.QtWidgets import QApplication, QMessageBox

# Import settings
import settings

# Import modules
from src.camera.capture import CameraCapture
from src.detectors.face_detector import FaceDetector
from src.detectors.hand_detector import HandDetector
from src.effects.face_replacer import FaceReplacer
from src.effects.accessories import Accessories
from src.ui.main_window import MainWindow
from src.utils.performance import PerformanceMonitor


class FaceFunApp:
    """Main application class."""
    
    def __init__(self):
        """Initialize the application."""
        # Initialize camera
        self.camera = CameraCapture(
            camera_index=settings.CAMERA_INDEX,
            width=settings.CAMERA_WIDTH,
            height=settings.CAMERA_HEIGHT,
            fps=settings.CAMERA_FPS
        )
        
        # Initialize detectors
        self.face_detector = FaceDetector(
            max_num_faces=settings.MAX_NUM_FACES,
            min_detection_confidence=settings.MIN_FACE_DETECTION_CONFIDENCE,
            min_tracking_confidence=settings.MIN_FACE_TRACKING_CONFIDENCE,
            refine_landmarks=settings.REFINE_FACE_LANDMARKS
        )
        
        # Hand detector (lazy loaded)
        self.hand_detector = None
        self.hand_tracking_enabled = False
        
        # Initialize effects
        self.face_replacer = FaceReplacer()
        self.accessories = Accessories()
        
        # Load assets
        self.load_assets()
        
        # Performance monitor
        self.perf_monitor = PerformanceMonitor()
        
        # Current frame
        self.current_frame = None
        self.processed_frame = None
        
    def load_assets(self):
        """Load face replacement and accessory assets."""
        assets_dir = Path(__file__).parent / "assets"
        
        # Try to load face replacements
        faces_dir = assets_dir / "faces"
        if faces_dir.exists():
            for face_file in ["skeleton.png", "robot.png", "monster.png", "alien.png"]:
                face_path = faces_dir / face_file
                if face_path.exists():
                    name = face_file.replace(".png", "")
                    try:
                        self.face_replacer.load_replacement_image(name, str(face_path))
                        print(f"Loaded face replacement: {name}")
                    except Exception as e:
                        print(f"Failed to load {name}: {e}")
        
        # Try to load accessories
        accessories_dir = assets_dir / "accessories"
        if accessories_dir.exists():
            accessory_configs = [
                ("glasses.png", "glasses", "glasses"),
                ("crown.png", "crown", "hat"),
                ("mask.png", "mask", "nose")
            ]
            
            for filename, name, accessory_type in accessory_configs:
                accessory_path = accessories_dir / filename
                if accessory_path.exists():
                    try:
                        self.accessories.load_accessory(name, str(accessory_path), 
                                                       accessory_type)
                        print(f"Loaded accessory: {name}")
                    except Exception as e:
                        print(f"Failed to load {name}: {e}")
    
    def start(self):
        """Start the application."""
        # Start camera
        if not self.camera.start():
            QMessageBox.critical(None, "Error", 
                               "Failed to start camera. Please check your webcam.")
            return False
        
        print("Camera started successfully")
        return True
    
    def process_frame(self) -> np.ndarray:
        """
        Process the current frame with effects.
        
        Returns:
            Processed frame
        """
        # Read frame from camera
        ret, frame = self.camera.read()
        
        if not ret or frame is None:
            return self.processed_frame if self.processed_frame is not None else np.zeros((480, 640, 3), dtype=np.uint8)
        
        self.current_frame = frame.copy()
        result = frame.copy()
        
        # Detect face
        face_landmarks = self.face_detector.detect(frame)
        
        if face_landmarks is not None:
            # Get face information
            face_oval_points = self.face_detector.get_face_oval_points(face_landmarks)
            left_eye, right_eye = self.face_detector.get_eye_positions(face_landmarks)
            forehead = self.face_detector.get_forehead_position(face_landmarks)
            nose = self.face_detector.get_nose_position(face_landmarks)
            face_angle = self.face_detector.get_face_angle(face_landmarks)
            eye_distance = self.face_detector.get_eye_distance(face_landmarks)
            
            # Apply face replacement
            if self.face_replacer.is_active():
                result = self.face_replacer.replace_face(result, face_landmarks, 
                                                         face_oval_points)
            
            # Apply accessories
            result = self.accessories.apply_accessories(
                result, face_landmarks, left_eye, right_eye, forehead, nose,
                face_angle, eye_distance
            )
        
        # Hand tracking (if enabled)
        if self.hand_tracking_enabled:
            if self.hand_detector is None:
                # Lazy load hand detector
                self.hand_detector = HandDetector(
                    max_num_hands=settings.MAX_NUM_HANDS,
                    model_complexity=settings.HAND_MODEL_COMPLEXITY,
                    min_detection_confidence=settings.MIN_HAND_DETECTION_CONFIDENCE,
                    min_tracking_confidence=settings.MIN_HAND_TRACKING_CONFIDENCE
                )
                print("Hand detector initialized")
            
            hand_landmarks = self.hand_detector.detect(result)
            if hand_landmarks is not None:
                result = self.hand_detector.apply_hand_effect(result, hand_landmarks, 
                                                              effect="glow")
        
        # Update performance
        fps = self.perf_monitor.tick()
        
        # Draw FPS on frame
        cv2.putText(result, f"FPS: {fps:.1f}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        self.processed_frame = result
        return result
    
    def on_face_replacement_changed(self, name):
        """Handle face replacement change."""
        self.face_replacer.set_replacement(name)
        print(f"Face replacement: {name}")
    
    def on_accessory_changed(self, name, active):
        """Handle accessory change."""
        self.accessories.set_accessory(name, active)
        print(f"Accessory {name}: {'ON' if active else 'OFF'}")
    
    def on_hand_tracking_changed(self, enabled):
        """Handle hand tracking toggle."""
        self.hand_tracking_enabled = enabled
        print(f"Hand tracking: {'ON' if enabled else 'OFF'}")
    
    def on_reset(self):
        """Handle reset."""
        self.face_replacer.set_replacement(None)
        self.accessories.clear_all()
        self.hand_tracking_enabled = False
        print("Reset all effects")
    
    def on_photo_capture(self):
        """Handle photo capture."""
        if self.processed_frame is not None:
            # Create photos directory
            photos_dir = Path(__file__).parent / "photos"
            photos_dir.mkdir(exist_ok=True)
            
            # Generate filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = photos_dir / f"face_fun_{timestamp}.png"
            
            # Save photo
            cv2.imwrite(str(filename), self.processed_frame)
            print(f"Photo saved: {filename}")
            
            QMessageBox.information(None, "Photo Saved", 
                                  f"Photo saved to:\n{filename}")
    
    def stop(self):
        """Stop the application."""
        self.camera.stop()
        self.face_detector.close()
        if self.hand_detector is not None:
            self.hand_detector.close()
        print("Application stopped")


def main():
    """Main entry point."""
    # Create Qt application
    app = QApplication(sys.argv)
    
    # Create and configure main window
    window = MainWindow(
        window_title=settings.WINDOW_TITLE,
        display_width=settings.DISPLAY_WIDTH,
        display_height=settings.DISPLAY_HEIGHT
    )
    
    # Create Face Fun app
    face_fun = FaceFunApp()
    
    # Connect callbacks
    window.set_frame_callback(face_fun.process_frame)
    window.set_face_replacement_callback(face_fun.on_face_replacement_changed)
    window.set_accessory_callback(face_fun.on_accessory_changed)
    window.set_hand_tracking_callback(face_fun.on_hand_tracking_changed)
    window.set_reset_callback(face_fun.on_reset)
    window.set_photo_callback(face_fun.on_photo_capture)
    
    # Start application
    if not face_fun.start():
        return 1
    
    # Show window
    window.show()
    
    # Run application
    try:
        exit_code = app.exec_()
    finally:
        face_fun.stop()
    
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
