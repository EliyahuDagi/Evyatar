# Evyatar's Face Fun 🎭

An interactive computer vision demo for kids featuring real-time face tracking, fun face replacements, accessories, and hand segmentation effects.

## Features

- 📹 **Live Camera Feed** - See yourself in real-time
- 🦴 **Face Replacements** - Replace your face with skeleton, robot, monster, or alien
- 👓 **Accessories** - Add glasses, crowns, and masks
- ✋ **Hand Tracking** - Wave your hand and see it glow with effects
- 📸 **Photo Capture** - Take photos with effects applied
- ⚡ **Fast Performance** - Optimized for laptops (30 FPS target)

## Requirements

- Python 3.9 or higher
- Webcam
- Windows 10/11 (or macOS/Linux with minor modifications)

## Installation

1. **Install Python dependencies:**
```powershell
pip install -r requirements.txt
```

2. **Add assets (optional):**
   - Place face replacement images in `assets/faces/` (skeleton.png, robot.png, monster.png, alien.png)
   - Place accessory images in `assets/accessories/` (glasses.png, crown.png, mask.png)
   - All images should be PNG format with transparent backgrounds

## Running the Application

```powershell
python main.py
```

## Controls

### Face Replacements (Choose one)
- **🦴 Skeleton** - Replace your face with a skeleton
- **🤖 Robot** - Transform into a robot
- **👹 Monster** - Become a monster
- **👽 Alien** - Look like an alien

### Accessories (Can combine multiple)
- **👓 Glasses** - Add cool glasses
- **👑 Crown** - Wear a crown
- **🎭 Mask** - Put on a mask

### Special Effects
- **✋ Wave Hand!** - Enable hand tracking and wave to see glowing effects
- **📸 Take Photo** - Capture the current view (saves to `photos/` folder)
- **🔄 Reset All** - Clear all effects and start fresh

## How It Works

The application uses:
- **MediaPipe Face Mesh** - For fast and accurate face detection/tracking (468 landmarks)
- **MediaPipe Hands** - For hand detection and segmentation (21 landmarks)
- **OpenCV** - For image processing and camera capture
- **PyQt5** - For the user interface

### Performance Optimizations
- Multi-threaded camera capture for smooth video
- Processing at 640x480, displaying at 1280x720
- Lazy loading of hand detector (only when needed)
- Efficient frame dropping when processing is slow

## Project Structure

```
Evyatar/
├── main.py                 # Application entry point
├── settings.py             # Configuration settings
├── requirements.txt        # Python dependencies
├── src/
│   ├── camera/
│   │   └── capture.py      # Threaded camera capture
│   ├── detectors/
│   │   ├── face_detector.py   # Face detection/tracking
│   │   └── hand_detector.py   # Hand detection/segmentation
│   ├── effects/
│   │   ├── face_replacer.py   # Face replacement logic
│   │   └── accessories.py     # Accessories overlay
│   ├── ui/
│   │   └── main_window.py     # PyQt5 UI
│   └── utils/
│       ├── image_utils.py     # Image processing utilities
│       └── performance.py     # FPS monitoring
├── assets/
│   ├── faces/              # Face replacement images
│   └── accessories/        # Accessory images
└── photos/                 # Captured photos (created automatically)
```

## Creating Custom Assets

### Face Replacements
- Format: PNG with alpha channel (transparent background)
- Size: 512x512 or 1024x1024 pixels
- File size: Keep under 500KB for best performance
- Shape: Should roughly match a face shape

### Accessories
- Format: PNG with alpha channel
- Glasses: ~400x150 pixels
- Hats/Crowns: ~300x300 pixels
- File size: Keep under 200KB

You can find free assets at:
- [Freepik](https://www.freepik.com/)
- [Flaticon](https://www.flaticon.com/)
- Create your own in GIMP, Photoshop, or Procreate

## Configuration

Edit `settings.py` to adjust:
- Camera resolution and FPS
- Detection confidence thresholds
- UI appearance
- Performance settings

## Troubleshooting

**Camera not working:**
- Check camera permissions in Windows Settings
- Try changing `CAMERA_INDEX` in settings.py (try 0, 1, or 2)

**Low FPS:**
- Reduce `CAMERA_WIDTH` and `CAMERA_HEIGHT` in settings.py
- Set `PROCESS_EVERY_N_FRAMES = 2` to skip frames
- Close other applications using the camera

**Face not detected:**
- Ensure good lighting
- Face the camera directly
- Lower `MIN_FACE_DETECTION_CONFIDENCE` in settings.py

**Hand tracking not working:**
- Make sure "Wave Hand!" button is clicked
- Wave your hand clearly in front of the camera
- Ensure good lighting

## Credits

Built using:
- [MediaPipe](https://google.github.io/mediapipe/) by Google
- [OpenCV](https://opencv.org/)
- [PyQt5](https://www.riverbankcomputing.com/software/pyqt/)

## License

This is a demo project for educational purposes.

---

**Have fun! 🎉**
