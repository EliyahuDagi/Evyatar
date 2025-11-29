"""
Quick Asset Creator - Generate simple test assets for Face Fun
This creates basic colored shapes for testing the application.
"""
import cv2
import numpy as np
from pathlib import Path


def create_simple_face_replacement(name, color, output_path):
    """Create a simple colored face shape."""
    # Create 512x512 transparent image
    img = np.zeros((512, 512, 4), dtype=np.uint8)
    
    # Draw a circle (face shape)
    center = (256, 256)
    radius = 200
    cv2.circle(img, center, radius, (*color, 255), -1)
    
    # Add eyes
    cv2.circle(img, (200, 200), 30, (0, 0, 0, 255), -1)
    cv2.circle(img, (312, 200), 30, (0, 0, 0, 255), -1)
    
    # Add mouth (smile)
    cv2.ellipse(img, (256, 280), (80, 60), 0, 0, 180, (0, 0, 0, 255), 3)
    
    # Add text label
    cv2.putText(img, name.upper(), (140, 450), cv2.FONT_HERSHEY_BOLD, 
                1, (255, 255, 255, 255), 2)
    
    cv2.imwrite(str(output_path), img)
    print(f"Created: {output_path}")


def create_simple_glasses(output_path):
    """Create simple glasses accessory."""
    img = np.zeros((150, 400, 4), dtype=np.uint8)
    
    # Left lens
    cv2.ellipse(img, (75, 75), (60, 50), 0, 0, 360, (50, 50, 50, 255), -1)
    cv2.ellipse(img, (75, 75), (55, 45), 0, 0, 360, (200, 200, 200, 180), -1)
    
    # Right lens
    cv2.ellipse(img, (325, 75), (60, 50), 0, 0, 360, (50, 50, 50, 255), -1)
    cv2.ellipse(img, (325, 75), (55, 45), 0, 0, 360, (200, 200, 200, 180), -1)
    
    # Bridge
    cv2.line(img, (135, 75), (265, 75), (50, 50, 50, 255), 8)
    
    # Temples
    cv2.line(img, (15, 75), (15, 75), (50, 50, 50, 255), 5)
    cv2.line(img, (385, 75), (385, 75), (50, 50, 50, 255), 5)
    
    cv2.imwrite(str(output_path), img)
    print(f"Created: {output_path}")


def create_simple_crown(output_path):
    """Create simple crown accessory."""
    img = np.zeros((200, 300, 4), dtype=np.uint8)
    
    # Crown base
    points = np.array([
        [50, 150],
        [50, 100],
        [80, 50],
        [110, 100],
        [150, 30],
        [190, 100],
        [220, 50],
        [250, 100],
        [250, 150]
    ], np.int32)
    
    cv2.fillPoly(img, [points], (255, 215, 0, 255))  # Gold color
    cv2.polylines(img, [points], False, (218, 165, 32, 255), 3)
    
    # Add jewels
    cv2.circle(img, (80, 70), 10, (255, 0, 0, 255), -1)  # Red
    cv2.circle(img, (150, 50), 12, (0, 255, 255, 255), -1)  # Cyan
    cv2.circle(img, (220, 70), 10, (0, 255, 0, 255), -1)  # Green
    
    cv2.imwrite(str(output_path), img)
    print(f"Created: {output_path}")


def create_simple_mask(output_path):
    """Create simple nose mask accessory."""
    img = np.zeros((150, 150, 4), dtype=np.uint8)
    
    # Nose shape
    points = np.array([
        [75, 30],
        [50, 80],
        [60, 120],
        [75, 140],
        [90, 120],
        [100, 80]
    ], np.int32)
    
    cv2.fillPoly(img, [points], (255, 150, 100, 255))  # Skin color
    cv2.polylines(img, [points], True, (200, 120, 80, 255), 2)
    
    # Nostrils
    cv2.ellipse(img, (65, 120), (8, 12), 0, 0, 360, (100, 60, 40, 255), -1)
    cv2.ellipse(img, (85, 120), (8, 12), 0, 0, 360, (100, 60, 40, 255), -1)
    
    cv2.imwrite(str(output_path), img)
    print(f"Created: {output_path}")


def main():
    """Generate all test assets."""
    print("=" * 50)
    print("Face Fun - Quick Asset Creator")
    print("=" * 50)
    print()
    
    # Get base directory
    base_dir = Path(__file__).parent
    faces_dir = base_dir / "assets" / "faces"
    accessories_dir = base_dir / "assets" / "accessories"
    
    # Create directories if they don't exist
    faces_dir.mkdir(parents=True, exist_ok=True)
    accessories_dir.mkdir(parents=True, exist_ok=True)
    
    print("Creating face replacements...")
    print()
    
    # Create face replacements with different colors
    face_replacements = [
        ("skeleton", (240, 240, 240)),  # White
        ("robot", (180, 180, 180)),     # Gray
        ("monster", (100, 200, 100)),   # Green
        ("alien", (150, 150, 255))      # Light blue
    ]
    
    for name, color in face_replacements:
        output_path = faces_dir / f"{name}.png"
        create_simple_face_replacement(name, color, output_path)
    
    print()
    print("Creating accessories...")
    print()
    
    # Create accessories
    create_simple_glasses(accessories_dir / "glasses.png")
    create_simple_crown(accessories_dir / "crown.png")
    create_simple_mask(accessories_dir / "mask.png")
    
    print()
    print("=" * 50)
    print("Asset creation complete!")
    print("=" * 50)
    print()
    print(f"Face replacements: {faces_dir}")
    print(f"Accessories: {accessories_dir}")
    print()
    print("You can now run the application with: python main.py")
    print()
    print("Note: These are simple test assets. For better results,")
    print("replace them with professional PNG images with transparent backgrounds.")


if __name__ == "__main__":
    main()
