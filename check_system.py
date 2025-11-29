"""
System check script - Verify all dependencies and camera before running the app.
"""
import sys
from pathlib import Path


def check_python_version():
    """Check Python version."""
    print("Checking Python version...")
    version = sys.version_info
    print(f"  Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 9):
        print("  ❌ Python 3.9+ required")
        return False
    print("  ✅ Python version OK")
    return True


def check_dependencies():
    """Check if required packages are installed."""
    print("\nChecking dependencies...")
    
    dependencies = {
        "cv2": "opencv-python",
        "mediapipe": "mediapipe",
        "PyQt5": "PyQt5",
        "numpy": "numpy",
        "PIL": "Pillow"
    }
    
    all_ok = True
    for module, package in dependencies.items():
        try:
            if module == "cv2":
                import cv2
                version = cv2.__version__
            elif module == "mediapipe":
                import mediapipe
                version = mediapipe.__version__
            elif module == "PyQt5":
                import PyQt5
                version = PyQt5.QtCore.PYQT_VERSION_STR
            elif module == "numpy":
                import numpy
                version = numpy.__version__
            elif module == "PIL":
                import PIL
                version = PIL.__version__
            
            print(f"  ✅ {package} ({version})")
        except ImportError:
            print(f"  ❌ {package} - NOT INSTALLED")
            all_ok = False
    
    return all_ok


def check_camera():
    """Check if camera is accessible."""
    print("\nChecking camera...")
    
    try:
        import cv2
        
        # Try to open camera
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("  ❌ Camera not accessible (trying index 0)")
            print("     Try closing other apps using the camera")
            return False
        
        # Try to read a frame
        ret, frame = cap.read()
        cap.release()
        
        if not ret:
            print("  ❌ Camera opened but cannot read frames")
            return False
        
        print(f"  ✅ Camera OK ({frame.shape[1]}x{frame.shape[0]})")
        return True
        
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return False


def check_assets():
    """Check if assets are available."""
    print("\nChecking assets...")
    
    base_dir = Path(__file__).parent
    faces_dir = base_dir / "assets" / "faces"
    accessories_dir = base_dir / "assets" / "accessories"
    
    faces_count = 0
    accessories_count = 0
    
    if faces_dir.exists():
        faces_count = len(list(faces_dir.glob("*.png")))
    
    if accessories_dir.exists():
        accessories_count = len(list(accessories_dir.glob("*.png")))
    
    if faces_count > 0:
        print(f"  ✅ Found {faces_count} face replacement(s)")
    else:
        print(f"  ⚠️  No face replacements found")
        print(f"     Run: python create_assets.py")
    
    if accessories_count > 0:
        print(f"  ✅ Found {accessories_count} accessory(ies)")
    else:
        print(f"  ⚠️  No accessories found")
        print(f"     Run: python create_assets.py")
    
    return faces_count > 0 or accessories_count > 0


def check_directory_structure():
    """Check if directory structure is correct."""
    print("\nChecking directory structure...")
    
    base_dir = Path(__file__).parent
    required_dirs = [
        "src",
        "src/camera",
        "src/detectors",
        "src/effects",
        "src/ui",
        "src/utils",
        "assets",
        "assets/faces",
        "assets/accessories"
    ]
    
    all_ok = True
    for dir_path in required_dirs:
        full_path = base_dir / dir_path
        if full_path.exists():
            print(f"  ✅ {dir_path}/")
        else:
            print(f"  ❌ {dir_path}/ - MISSING")
            all_ok = False
    
    return all_ok


def main():
    """Run all checks."""
    print("=" * 60)
    print("Face Fun - System Check")
    print("=" * 60)
    print()
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Camera", check_camera),
        ("Directory Structure", check_directory_structure),
        ("Assets", check_assets)
    ]
    
    results = {}
    for name, check_func in checks:
        results[name] = check_func()
    
    print()
    print("=" * 60)
    print("Summary")
    print("=" * 60)
    
    critical_checks = ["Python Version", "Dependencies", "Camera", "Directory Structure"]
    critical_ok = all(results.get(check, False) for check in critical_checks)
    
    if critical_ok:
        print("✅ All critical checks passed!")
        print()
        print("You can now run the application:")
        print("  python main.py")
        print("  or")
        print("  .\\run.ps1")
        
        if not results.get("Assets", False):
            print()
            print("⚠️  Consider creating test assets first:")
            print("  python create_assets.py")
    else:
        print("❌ Some critical checks failed!")
        print()
        print("Please fix the issues above before running the app.")
        
        if not results.get("Dependencies", False):
            print()
            print("To install dependencies:")
            print("  pip install -r requirements.txt")
    
    print()
    print("=" * 60)
    
    return 0 if critical_ok else 1


if __name__ == "__main__":
    sys.exit(main())
