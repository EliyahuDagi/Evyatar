"""Threaded camera capture module."""
import cv2
import threading
import queue
from typing import Optional, Tuple
import numpy as np


class CameraCapture:
    """Threaded camera capture for smooth video processing."""
    
    def __init__(self, camera_index: int = 0, width: int = 640, 
                 height: int = 480, fps: int = 30):
        """
        Initialize camera capture.
        
        Args:
            camera_index: Camera device index
            width: Frame width
            height: Frame height
            fps: Target frames per second
        """
        self.camera_index = camera_index
        self.width = width
        self.height = height
        self.fps = fps
        
        self.cap: Optional[cv2.VideoCapture] = None
        self.frame_queue = queue.Queue(maxsize=2)
        self.running = False
        self.thread: Optional[threading.Thread] = None
        
    def start(self) -> bool:
        """
        Start camera capture.
        
        Returns:
            True if successful, False otherwise
        """
        if self.running:
            return True
        
        self.cap = cv2.VideoCapture(self.camera_index)
        
        if not self.cap.isOpened():
            return False
        
        # Configure camera
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        self.cap.set(cv2.CAP_PROP_FPS, self.fps)
        
        self.running = True
        self.thread = threading.Thread(target=self._capture_loop, daemon=True)
        self.thread.start()
        
        return True
    
    def _capture_loop(self):
        """Internal capture loop running in thread."""
        while self.running and self.cap is not None:
            ret, frame = self.cap.read()
            
            if not ret:
                continue
            
            # Flip for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Put frame in queue, drop old frames if full
            try:
                self.frame_queue.put(frame, block=False)
            except queue.Full:
                # Drop oldest frame
                try:
                    self.frame_queue.get_nowait()
                    self.frame_queue.put(frame, block=False)
                except:
                    pass
    
    def read(self) -> Tuple[bool, Optional[np.ndarray]]:
        """
        Read the latest frame.
        
        Returns:
            Tuple of (success, frame)
        """
        if not self.running:
            return False, None
        
        try:
            frame = self.frame_queue.get(timeout=0.1)
            return True, frame
        except queue.Empty:
            return False, None
    
    def stop(self):
        """Stop camera capture."""
        self.running = False
        
        if self.thread is not None:
            self.thread.join(timeout=1.0)
            self.thread = None
        
        if self.cap is not None:
            self.cap.release()
            self.cap = None
        
        # Clear queue
        while not self.frame_queue.empty():
            try:
                self.frame_queue.get_nowait()
            except queue.Empty:
                break
    
    def is_running(self) -> bool:
        """
        Check if camera is running.
        
        Returns:
            True if running, False otherwise
        """
        return self.running
    
    def get_resolution(self) -> Tuple[int, int]:
        """
        Get actual camera resolution.
        
        Returns:
            Tuple of (width, height)
        """
        if self.cap is not None and self.cap.isOpened():
            width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            return width, height
        return self.width, self.height
