# Installation & Setup Guide

## Quick Start (3 Steps)

### Step 1: Install Dependencies
```powershell
pip install -r requirements.txt
```

This will install:
- opencv-python (computer vision)
- mediapipe (face and hand tracking)
- PyQt5 (user interface)
- numpy (numerical operations)
- Pillow (image handling)

### Step 2: Create Test Assets
```powershell
python create_assets.py
```

This creates simple test images for face replacements and accessories.

### Step 3: Run the Application
```powershell
python main.py
```

Or use the convenient script:
```powershell
.\run.ps1
```

## Detailed Installation

### Prerequisites

1. **Python 3.9 or higher**
   - Download from: https://www.python.org/downloads/
   - During installation, check "Add Python to PATH"
   - Verify: `python --version`

2. **Working Webcam**
   - Built-in laptop camera or USB webcam
   - Ensure camera permissions are granted

3. **Windows 10/11**
   - Should also work on macOS/Linux with minor adjustments

### Installing Python Packages

Open PowerShell in the project directory and run:

```powershell
# Upgrade pip first (recommended)
python -m pip install --upgrade pip

# Install all requirements
pip install -r requirements.txt
```

**If you encounter errors:**

1. **OpenCV installation fails:**
   ```powershell
   pip install opencv-python-headless==4.8.1.78
   ```

2. **MediaPipe installation fails:**
   ```powershell
   # Try without version constraint
   pip install mediapipe
   ```

3. **PyQt5 installation fails:**
   ```powershell
   # Try PyQt6 as alternative (requires code modification)
   pip install PyQt6
   ```

### Verifying Installation

Test if packages are installed correctly:

```powershell
python -c "import cv2; print('OpenCV:', cv2.__version__)"
python -c "import mediapipe; print('MediaPipe:', mediapipe.__version__)"
python -c "import PyQt5; print('PyQt5: OK')"
```

All commands should complete without errors.

## Creating Assets

### Option 1: Use the Asset Creator (Quick)

```powershell
python create_assets.py
```

This creates simple test assets automatically. Good for testing!

### Option 2: Download Professional Assets

1. Visit free asset websites:
   - [Freepik](https://www.freepik.com/)
   - [Flaticon](https://www.flaticon.com/)
   - [Pngtree](https://pngtree.com/)

2. Search for:
   - "skeleton face PNG transparent"
   - "robot face cartoon PNG"
   - "monster face PNG"
   - "sunglasses PNG transparent"
   - "crown PNG transparent"

3. Download and save as:
   - `assets/faces/skeleton.png`
   - `assets/faces/robot.png`
   - `assets/faces/monster.png`
   - `assets/faces/alien.png`
   - `assets/accessories/glasses.png`
   - `assets/accessories/crown.png`
   - `assets/accessories/mask.png`

### Option 3: Create Your Own

Use any image editor (GIMP, Photoshop, Paint.NET):
1. Create canvas with transparent background
2. Draw or import face/accessory
3. Export as PNG with transparency
4. Save to appropriate folder

## Running the Application

### Method 1: Direct Python
```powershell
python main.py
```

### Method 2: PowerShell Script
```powershell
.\run.ps1
```
This script checks dependencies and provides helpful feedback.

### Method 3: Quick Start
```powershell
.\start.ps1
```
Minimal script that just launches the app.

## First Run

When you run the application:

1. **Camera Permission**
   - Windows may ask for camera permission
   - Click "Allow"

2. **Application Window**
   - Main window shows camera feed
   - Control buttons at the bottom
   - FPS counter in top-left

3. **Testing Features**
   - Click face replacement buttons to test
   - Click accessory buttons (can combine multiple)
   - Click "Wave Hand!" and wave to see hand effects
   - Click "Take Photo" to capture

## Troubleshooting

### Camera Issues

**"Failed to start camera"**
- Check if another app is using the camera (Teams, Zoom, etc.)
- Close other apps and try again
- Try changing camera index in `settings.py`:
  ```python
  CAMERA_INDEX = 1  # Try 0, 1, or 2
  ```

**Camera shows black screen**
- Check camera privacy settings in Windows
- Go to: Settings > Privacy > Camera
- Ensure "Allow apps to access your camera" is ON

### Performance Issues

**Low FPS (below 15)**
1. Edit `settings.py`:
   ```python
   CAMERA_WIDTH = 320
   CAMERA_HEIGHT = 240
   PROCESS_EVERY_N_FRAMES = 2
   ```

2. Close other applications

3. Disable hand tracking when not needed

**Jittery overlays**
- Normal on weak hardware
- Face tracking is optimized for smoothness
- Some jitter is expected in real-time processing

### Face Detection Issues

**Face not detected**
- Ensure good lighting
- Face the camera directly
- Remove glasses or hat temporarily
- Lower confidence in `settings.py`:
  ```python
  MIN_FACE_DETECTION_CONFIDENCE = 0.3
  ```

**Multiple faces detected (if testing with friends)**
- Change `settings.py`:
  ```python
  MAX_NUM_FACES = 2
  ```

### Hand Tracking Issues

**Hand effects not showing**
- Click "Wave Hand!" button first
- Wave hand clearly in front of camera
- Ensure good lighting
- Hand must be clearly visible

**Hand tracking is slow**
- This is normal - hand tracking is more intensive
- Expect 20-25 FPS when active
- Disable when not needed

### Asset Issues

**"Loaded 0 faces and 0 accessories"**
- Assets not found
- Run `python create_assets.py` to create test assets
- Check folder structure matches expected paths

**Assets loaded but not showing**
- Check PNG has transparent background
- Verify file names match exactly (lowercase)
- Check console for error messages

## Configuration

Edit `settings.py` to customize:

```python
# Camera
CAMERA_INDEX = 0          # Try 0, 1, or 2
CAMERA_WIDTH = 640        # Lower for better performance
CAMERA_HEIGHT = 480

# Performance
PROCESS_EVERY_N_FRAMES = 1  # Set to 2 or 3 to skip frames

# Detection
MIN_FACE_DETECTION_CONFIDENCE = 0.5  # Lower to detect harder
MAX_NUM_FACES = 1                    # Increase for multiple people

# Display
DISPLAY_WIDTH = 1280      # Window size
DISPLAY_HEIGHT = 720
```

## Advanced Usage

### Taking Photos

- Photos saved to `photos/` folder
- Filename format: `face_fun_YYYYMMDD_HHMMSS.png`
- Includes all active effects

### Combining Effects

You can combine:
- ONE face replacement at a time
- MULTIPLE accessories simultaneously
- Hand tracking with any combination

### Performance Monitoring

- FPS shown in top-left of video
- Also displayed in bottom-left of window
- Target: 30 FPS (face only), 20-25 FPS (with hand tracking)

## For Presentation

### Setup Checklist
- [ ] Dependencies installed
- [ ] Assets created/downloaded
- [ ] Camera working
- [ ] Application tested
- [ ] Good lighting setup
- [ ] Background cleaned (optional)

### Demo Flow
1. Start with just camera view
2. Add a face replacement (skeleton is fun!)
3. Add glasses accessory
4. Click "Wave Hand!" and wave
5. Take a photo
6. Click "Reset All"
7. Let kids try different combinations

### Tips for Kids
- Keep instructions simple
- One button at a time initially
- Let them experiment freely
- Photo feature is popular!
- Hand tracking is the coolest part

## Getting Help

If you encounter issues:

1. Check console output for error messages
2. Verify all dependencies installed
3. Test camera with another app first
4. Check README.md for additional info
5. Review settings.py for configuration options

## Next Steps

- Replace test assets with professional images
- Adjust settings for your hardware
- Add more face replacements
- Create custom accessories
- Experiment with different effects

**Have fun! 🎉**
