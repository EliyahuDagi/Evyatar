# Presentation Quick Reference Guide

## Setup (Do Before Presentation)

### 1. Install Everything
```powershell
# Install dependencies
pip install -r requirements.txt

# Create test assets
python create_assets.py

# Test the system
python check_system.py
```

### 2. Test Run
```powershell
python main.py
```
- Verify camera works
- Test all buttons
- Check FPS (should be 25-30)
- Take a test photo

### 3. Prepare Environment
- Good lighting (face the window or use desk lamp)
- Clean background (optional but nice)
- Close unnecessary apps (especially camera apps)
- Set window to fullscreen or large size

## During Presentation

### Starting the App
```powershell
python main.py
```

### Demo Flow (Recommended Order)

#### Part 1: Introduction (2 min)
1. "This is a computer vision demo"
2. "It can see your face and hands in real-time"
3. "Let's try some fun effects!"

#### Part 2: Face Tracking (3 min)
1. Show just the camera view
2. Explain: "The computer finds my face using 468 points"
3. Click **🦴 Skeleton**
   - "Now I'm a skeleton!"
4. Click it again to turn off
5. Try **🤖 Robot** or **👹 Monster**
   - Let kids vote which one to try

#### Part 3: Accessories (2 min)
1. Reset all first
2. Click **👓 Glasses**
   - "The computer knows where my eyes are"
3. Add **👑 Crown**
   - "I can wear multiple things at once!"
4. Add **🎭 Mask**
5. Show how they rotate when you tilt your head

#### Part 4: Face + Accessories (2 min)
1. Reset
2. Pick a face replacement
3. Add accessories on top
4. "Can you wear glasses if you're a skeleton? Yes!"

#### Part 5: Hand Tracking (3 min) ⭐ Kids love this!
1. Click **✋ Wave Hand!**
2. Wave your hand
3. "The computer finds 21 points on my hand"
4. Show the glowing effect
5. Let a kid try waving

#### Part 6: Photo Time (2 min)
1. Apply cool effects
2. Click **📸 Take Photo**
3. Show where it saved
4. "You can take these home!"

#### Part 7: Q&A (3 min)
Common questions:
- "How does it work?" → MediaPipe AI models
- "Can it track multiple people?" → Yes, but slower
- "Why is it fast?" → Optimized for laptops
- "Can I make my own effects?" → Yes! Add PNG images

### Button Quick Reference

| Button | Effect | Can Combine? |
|--------|--------|--------------|
| 🦴 Skeleton | Replace face | No (only 1 face) |
| 🤖 Robot | Replace face | No (only 1 face) |
| 👹 Monster | Replace face | No (only 1 face) |
| 👽 Alien | Replace face | No (only 1 face) |
| 👓 Glasses | Add glasses | Yes |
| 👑 Crown | Add crown | Yes |
| 🎭 Mask | Add mask | Yes |
| ✋ Wave Hand | Track hand | Yes |
| 📸 Take Photo | Save image | Always |
| 🔄 Reset All | Clear effects | Always |

### Tips for Smooth Demo

✅ **Do:**
- Face the camera directly
- Keep head movements slow and smooth
- Use good lighting
- Explain what you're doing as you click
- Let kids shout out which effect to try
- Show the FPS counter (top-left)
- Take photos of kids with effects

❌ **Don't:**
- Move too fast (tracking needs time)
- Cover your face completely
- Have multiple faces in view (confuses it)
- Rapid-fire click buttons
- Stand too close or too far

### Troubleshooting During Demo

| Problem | Quick Fix |
|---------|-----------|
| Face not detected | Better lighting, face camera directly |
| Slow/laggy | Close other apps, click Reset |
| Camera black | Check if Teams/Zoom is using it |
| Effects look weird | Click Reset and reapply |
| Hand not tracking | Click "Wave Hand!" first, wave clearly |

### Interactive Ideas

1. **Kids Vote**
   - "Should I be a skeleton or a robot?"
   - Let them choose effects

2. **Comparison Game**
   - "What's faster - face tracking or hand tracking?"
   - Show FPS difference

3. **Accessory Mix**
   - "How many accessories can we wear?"
   - Add all three and show it works

4. **Photo Contest**
   - "Who can make the silliest face?"
   - Take photos with effects

5. **Technical Challenge**
   - "Can you make me look like a robot with glasses?"
   - Show combining effects

## Technical Talking Points

### Face Tracking
- Uses **MediaPipe Face Mesh**
- Detects **468 3D points** on face
- Runs at **30 FPS** on laptop CPU
- No GPU needed!

### Hand Tracking
- Uses **MediaPipe Hands**
- Detects **21 points** per hand
- Runs at **20-25 FPS**
- Only loads when you click the button (efficient!)

### Why It's Fast
- Processing at **640x480** (smaller = faster)
- Displaying at **1280x720** (looks good)
- **Multi-threaded** camera capture
- **Lazy loading** of hand detector
- **Smart algorithms** from Google

### Cool Facts for Kids
- "The skeleton face is made of **pixels** - little colored dots"
- "The computer doesn't really 'see' - it does math on numbers"
- "Each frame is processed in **33 milliseconds** - faster than you can blink!"
- "The same technology is in Snapchat filters"

## After the Demo

### Clean Up
- Close the application (X button or Ctrl+C in console)
- Photos saved in `photos/` folder
- Can share photos with kids/parents

### Follow-Up Ideas
- Show them the code (if interested)
- Explain how to add their own images
- Discuss other computer vision applications:
  - Self-driving cars
  - Face ID on phones
  - Sports motion tracking
  - Medical imaging

### Assets for Next Time
- Replace test assets with professional ones
- Create custom themed effects (holiday, sports, etc.)
- Add more accessories
- Create funny text overlays

## Emergency Backup Plan

If the app doesn't work:

1. **Have Screenshots**
   - Pre-capture demo screenshots
   - Show what it would look like

2. **Pre-recorded Video**
   - Record the demo beforehand
   - Play video if live demo fails

3. **Explain Without Demo**
   - Draw face landmarks on whiteboard
   - Show MediaPipe documentation
   - Discuss the concepts

## Performance Expectations

| Scenario | Expected FPS | Notes |
|----------|--------------|-------|
| Camera only | 60 FPS | Baseline |
| Face detection | 30-60 FPS | Very fast |
| Face replacement | 25-30 FPS | Good |
| Face + accessories | 25-30 FPS | Good |
| Face + hand tracking | 20-25 FPS | Acceptable |
| All features | 20-25 FPS | Still smooth |

## Questions Kids Might Ask

**"Can it track my dog?"**
- Not trained for animal faces, only humans
- But could be modified to do that!

**"What if I wear a mask?"**
- Might not work well - needs to see your face
- Medical masks cover too much

**"Can it see through walls?"**
- No! It only uses the camera
- Not like X-ray vision

**"Why does my face turn into a skeleton?"**
- Computer replaces your face pixels with skeleton pixels
- It's like Photoshop but in real-time

**"Is this how Snapchat works?"**
- Yes! Very similar technology
- Same MediaPipe library powers many apps

**"Can it steal my face?"**
- No data is saved except photos you choose to take
- Everything runs on your computer
- No internet needed

**"Will it work on my phone?"**
- Yes, but needs to be reprogrammed
- MediaPipe works on phones too

## Contact & Resources

- **GitHub**: Show the code structure
- **MediaPipe**: https://google.github.io/mediapipe/
- **OpenCV**: https://opencv.org/
- **Python**: https://www.python.org/

---

**Good luck with your presentation! 🎉**

Remember: Kids love the hand tracking most - save it for the climax!
