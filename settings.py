"""Configuration settings for the Face Fun application."""

# Camera settings
CAMERA_INDEX = 0
CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480
CAMERA_FPS = 30

# Display settings
DISPLAY_WIDTH = 1280
DISPLAY_HEIGHT = 720

# Face detection settings
MAX_NUM_FACES = 1
MIN_FACE_DETECTION_CONFIDENCE = 0.5
MIN_FACE_TRACKING_CONFIDENCE = 0.5
REFINE_FACE_LANDMARKS = False

# Hand detection settings
MAX_NUM_HANDS = 1
HAND_MODEL_COMPLEXITY = 0  # 0=lite (fastest), 1=full (more accurate)
MIN_HAND_DETECTION_CONFIDENCE = 0.5
MIN_HAND_TRACKING_CONFIDENCE = 0.5

# Performance settings
PROCESS_EVERY_N_FRAMES = 1  # Process every frame by default
FRAME_QUEUE_SIZE = 2

# UI settings
WINDOW_TITLE = "Evyatar's Face Fun 🎭"
BUTTON_HEIGHT = 70
BUTTON_FONT_SIZE = 14

# Asset paths
ASSETS_FACES_DIR = "assets/faces"
ASSETS_ACCESSORIES_DIR = "assets/accessories"

# Effect settings
BLEND_ALPHA = 0.85
MASK_BLUR_KERNEL = (21, 21)
MASK_BLUR_SIGMA = 11
