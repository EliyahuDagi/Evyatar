# Asset Requirements

This folder contains face replacement and accessory images for the Face Fun application.

## Required Assets

### Face Replacements (`assets/faces/`)
- `skeleton.png` - Skeleton face
- `robot.png` - Robot face
- `monster.png` - Monster face
- `alien.png` - Alien face

**Specifications:**
- Format: PNG with transparent background
- Recommended size: 512x512 or 1024x1024 pixels
- File size: < 500KB per image
- The image should roughly match face proportions

### Accessories (`assets/accessories/`)
- `glasses.png` - Glasses/sunglasses
- `crown.png` - Crown or hat
- `mask.png` - Nose accessory or party mask

**Specifications:**
- Format: PNG with transparent background
- Glasses: ~400x150 pixels
- Crown/Hat: ~300x300 pixels
- Mask: ~200x200 pixels
- File size: < 200KB per image

## Where to Find Assets

1. **Free Resources:**
   - [Freepik](https://www.freepik.com/) - Free vectors and PNGs
   - [Flaticon](https://www.flaticon.com/) - Free icons
   - [Pngtree](https://pngtree.com/) - PNG images
   - [Vecteezy](https://www.vecteezy.com/) - Free vectors

2. **Create Your Own:**
   - Use GIMP (free) or Photoshop
   - Draw in Procreate or similar apps
   - Use AI generation tools (DALL-E, Midjourney) with transparent background request

3. **Search Terms:**
   - "skeleton face PNG transparent"
   - "robot face cartoon PNG"
   - "monster face illustration PNG"
   - "sunglasses PNG transparent"
   - "crown PNG transparent"

## Quick Start Without Assets

The application will work without assets - you just won't see the face replacements or accessories. You can:
1. Run the app to test face and hand tracking
2. Add assets later by placing them in the correct folders
3. Restart the application to load new assets

## Testing Your Assets

1. Place your PNG files in the appropriate folders
2. Run `python main.py`
3. Check the console for messages like "Loaded face replacement: skeleton"
4. If assets don't load, check:
   - File names match exactly (lowercase)
   - Files are in PNG format
   - Transparent background exists
   - File paths are correct

## Creating Simple Test Assets

For quick testing, you can create simple colored shapes:
1. Open any image editor
2. Create a 512x512 canvas with transparent background
3. Draw a simple shape (circle, square, etc.)
4. Add colors and simple features
5. Export as PNG with transparency
6. Name appropriately and place in folder

This lets you test the overlay functionality before getting professional assets.
