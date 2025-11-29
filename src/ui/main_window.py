"""Main window UI for Face Fun application."""
import sys
import cv2
import numpy as np
from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                              QPushButton, QLabel, QGroupBox, QGridLayout)
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QImage, QPixmap, QFont
from typing import Optional, Callable


class MainWindow(QMainWindow):
    """Main application window."""
    
    def __init__(self, window_title: str = "Face Fun", 
                 display_width: int = 1280, display_height: int = 720):
        """
        Initialize main window.
        
        Args:
            window_title: Window title
            display_width: Display width
            display_height: Display height
        """
        super().__init__()
        
        self.display_width = display_width
        self.display_height = display_height
        
        # Callbacks
        self.frame_callback: Optional[Callable] = None
        self.face_replacement_callback: Optional[Callable] = None
        self.accessory_callback: Optional[Callable] = None
        self.hand_tracking_callback: Optional[Callable] = None
        self.reset_callback: Optional[Callable] = None
        self.photo_callback: Optional[Callable] = None
        
        # Setup UI
        self.setWindowTitle(window_title)
        self.setMinimumSize(display_width + 50, display_height + 300)
        
        # Create central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Video display
        self.video_label = QLabel()
        self.video_label.setFixedSize(display_width, display_height)
        self.video_label.setStyleSheet("background-color: black; border: 2px solid #333;")
        self.video_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(self.video_label, alignment=Qt.AlignCenter)
        
        # FPS label
        self.fps_label = QLabel("FPS: 0")
        self.fps_label.setStyleSheet("font-size: 12px; color: #666;")
        main_layout.addWidget(self.fps_label)
        
        # Store button states - initialize before creating controls
        self.face_replacement_buttons = {}
        self.accessory_buttons = {}
        self.hand_tracking_active = False
        
        # Controls
        controls_layout = self.create_controls()
        main_layout.addLayout(controls_layout)
        
        # Timer for updating display
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_display)
        self.timer.start(33)  # ~30 FPS
    
    def create_controls(self) -> QVBoxLayout:
        """
        Create control buttons.
        
        Returns:
            Layout with controls
        """
        layout = QVBoxLayout()
        
        # Face replacements group
        face_group = QGroupBox("Face Replacements")
        face_group.setStyleSheet("""
            QGroupBox {
                font-size: 16px;
                font-weight: bold;
                border: 2px solid #4CAF50;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """)
        face_layout = QHBoxLayout()
        
        face_replacements = [
            ("🦴 Skeleton", "skeleton"),
            ("🤖 Robot", "robot"),
            ("👹 Monster", "monster"),
            ("👽 Alien", "alien")
        ]
        
        for label, name in face_replacements:
            btn = self.create_effect_button(label, 
                lambda checked, n=name: self.on_face_replacement_clicked(n, checked))
            btn.setCheckable(True)
            face_layout.addWidget(btn)
            self.face_replacement_buttons[name] = btn
        
        face_group.setLayout(face_layout)
        layout.addWidget(face_group)
        
        # Accessories group
        accessory_group = QGroupBox("Accessories")
        accessory_group.setStyleSheet("""
            QGroupBox {
                font-size: 16px;
                font-weight: bold;
                border: 2px solid #2196F3;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """)
        accessory_layout = QHBoxLayout()
        
        accessories = [
            ("👓 Glasses", "glasses"),
            ("👑 Crown", "crown"),
            ("🎭 Mask", "mask")
        ]
        
        for label, name in accessories:
            btn = self.create_effect_button(label,
                lambda checked, n=name: self.on_accessory_clicked(n, checked))
            btn.setCheckable(True)
            accessory_layout.addWidget(btn)
            self.accessory_buttons[name] = btn
        
        accessory_group.setLayout(accessory_layout)
        layout.addWidget(accessory_group)
        
        # Action buttons
        action_layout = QHBoxLayout()
        
        self.hand_btn = self.create_effect_button("✋ Wave Hand!", 
            self.on_hand_tracking_clicked)
        self.hand_btn.setCheckable(True)
        self.hand_btn.setStyleSheet(self.hand_btn.styleSheet() + 
            "QPushButton { background-color: #FF9800; }")
        action_layout.addWidget(self.hand_btn)
        
        photo_btn = self.create_effect_button("📸 Take Photo", 
            self.on_photo_clicked)
        photo_btn.setStyleSheet(photo_btn.styleSheet() + 
            "QPushButton { background-color: #9C27B0; }")
        action_layout.addWidget(photo_btn)
        
        reset_btn = self.create_effect_button("🔄 Reset All", 
            self.on_reset_clicked)
        reset_btn.setStyleSheet(reset_btn.styleSheet() + 
            "QPushButton { background-color: #f44336; }")
        action_layout.addWidget(reset_btn)
        
        layout.addLayout(action_layout)
        
        return layout
    
    def create_effect_button(self, text: str, callback) -> QPushButton:
        """
        Create a styled effect button.
        
        Args:
            text: Button text
            callback: Click callback
        
        Returns:
            Configured button
        """
        btn = QPushButton(text)
        btn.setMinimumHeight(70)
        btn.setFont(QFont("Arial", 14, QFont.Bold))
        btn.clicked.connect(callback)
        btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
            QPushButton:checked {
                background-color: #2196F3;
                border: 3px solid #1976D2;
            }
        """)
        return btn
    
    def on_face_replacement_clicked(self, name: str, checked: bool):
        """Handle face replacement button click."""
        # Uncheck other face replacement buttons
        if checked:
            for btn_name, btn in self.face_replacement_buttons.items():
                if btn_name != name:
                    btn.setChecked(False)
        
        if self.face_replacement_callback:
            self.face_replacement_callback(name if checked else None)
    
    def on_accessory_clicked(self, name: str, checked: bool):
        """Handle accessory button click."""
        if self.accessory_callback:
            self.accessory_callback(name, checked)
    
    def on_hand_tracking_clicked(self, checked: bool):
        """Handle hand tracking button click."""
        self.hand_tracking_active = checked
        if self.hand_tracking_callback:
            self.hand_tracking_callback(checked)
    
    def on_photo_clicked(self):
        """Handle photo button click."""
        if self.photo_callback:
            self.photo_callback()
    
    def on_reset_clicked(self):
        """Handle reset button click."""
        # Uncheck all buttons
        for btn in self.face_replacement_buttons.values():
            btn.setChecked(False)
        for btn in self.accessory_buttons.values():
            btn.setChecked(False)
        self.hand_btn.setChecked(False)
        self.hand_tracking_active = False
        
        if self.reset_callback:
            self.reset_callback()
    
    def update_display(self):
        """Update video display."""
        if self.frame_callback:
            frame = self.frame_callback()
            if frame is not None:
                self.display_frame(frame)
    
    def display_frame(self, frame: np.ndarray):
        """
        Display a frame in the video label.
        
        Args:
            frame: Frame to display (BGR)
        """
        # Convert BGR to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Resize to display size
        resized = cv2.resize(rgb_frame, (self.display_width, self.display_height))
        
        # Convert to QImage
        height, width, channel = resized.shape
        bytes_per_line = 3 * width
        q_image = QImage(resized.data, width, height, bytes_per_line, 
                        QImage.Format_RGB888)
        
        # Display
        self.video_label.setPixmap(QPixmap.fromImage(q_image))
    
    def update_fps(self, fps: float):
        """
        Update FPS display.
        
        Args:
            fps: Current FPS
        """
        self.fps_label.setText(f"FPS: {fps:.1f}")
    
    def set_frame_callback(self, callback: Callable):
        """Set callback for getting frames."""
        self.frame_callback = callback
    
    def set_face_replacement_callback(self, callback: Callable):
        """Set callback for face replacement changes."""
        self.face_replacement_callback = callback
    
    def set_accessory_callback(self, callback: Callable):
        """Set callback for accessory changes."""
        self.accessory_callback = callback
    
    def set_hand_tracking_callback(self, callback: Callable):
        """Set callback for hand tracking toggle."""
        self.hand_tracking_callback = callback
    
    def set_reset_callback(self, callback: Callable):
        """Set callback for reset button."""
        self.reset_callback = callback
    
    def set_photo_callback(self, callback: Callable):
        """Set callback for photo capture."""
        self.photo_callback = callback
