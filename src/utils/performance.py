"""Performance monitoring utilities."""
import time
from collections import deque
from typing import Optional


class PerformanceMonitor:
    """Monitor FPS and performance metrics."""
    
    def __init__(self, window_size: int = 30):
        """
        Initialize performance monitor.
        
        Args:
            window_size: Number of frames to average over
        """
        self.window_size = window_size
        self.frame_times = deque(maxlen=window_size)
        self.last_time = time.time()
    
    def tick(self) -> float:
        """
        Record a frame tick.
        
        Returns:
            Current FPS
        """
        current_time = time.time()
        elapsed = current_time - self.last_time
        self.last_time = current_time
        
        if elapsed > 0:
            self.frame_times.append(elapsed)
        
        return self.get_fps()
    
    def get_fps(self) -> float:
        """
        Get current FPS.
        
        Returns:
            Frames per second
        """
        if not self.frame_times:
            return 0.0
        
        avg_time = sum(self.frame_times) / len(self.frame_times)
        return 1.0 / avg_time if avg_time > 0 else 0.0
    
    def get_avg_frame_time_ms(self) -> float:
        """
        Get average frame time in milliseconds.
        
        Returns:
            Average frame time in ms
        """
        if not self.frame_times:
            return 0.0
        
        avg_time = sum(self.frame_times) / len(self.frame_times)
        return avg_time * 1000
