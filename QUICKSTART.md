# 🚀 QUICK START GUIDE

## ⚡ Run Game in 3 Steps

### Step 1: Check Python
```bash
python3 --version
```
Should show Python 3.7 or higher.

### Step 2: Install Pygame
```bash
pip3 install pygame
```

### Step 3: Run Game
```bash
python3 racing_game.py
```

---

## 🎮 Game Controls

```
┌─────────────────────────────┐
│   A / ←    Move Left        │
│   D / →    Move Right       │
│   ENTER    Start Game       │
│   R        Restart          │
│   ESC      Quit             │
└─────────────────────────────┘
```

---

## 📊 Current Status

✅ **COMPLETE FEATURES:**
- Player car with smooth controls
- Obstacle spawning system
- Collision detection
- Health system with visual bar
- Score & high score tracking
- Speed increase system
- Level progression (every 1000 points)
- Scrolling road with 3 lanes
- Animated lane dividers
- Start screen
- Game over screen
- Car images (4 total)
- Clean, commented code

⚠️ **OPTIONAL (Not Required):**
- Sound effects (game works without them)
- Voice audio (game works without it)

---

## 📁 What You Have

```
Racing Game 🚗/
├── racing_game.py           ✅ Main game
├── create_images.py         ✅ Image generator
├── README.md                ✅ Full documentation
├── SOUND_SETUP.md           ✅ Sound guide
├── QUICKSTART.md            ✅ This file
├── images/
│   ├── player_car.png       ✅ Red player car
│   ├── obstacle_car_blue.png    ✅ Blue obstacle
│   ├── obstacle_car_yellow.png  ✅ Yellow obstacle
│   ├── obstacle_car_green.png   ✅ Green obstacle
│   └── obstacle_car_orange.png  ✅ Bonus orange car
└── sounds/                   ⚠️  Optional folder
```

---

## 🎯 Gameplay Tips

1. **Start the game** - Press ENTER on start screen
2. **Move left/right** - Use A/D or arrow keys
3. **Avoid blue/yellow/green cars** - They're obstacles!
4. **Watch your health** - Top right corner
5. **Score increases** - With time and distance
6. **Level up** - Every 1000 points
7. **Speed increases** - Game gets harder!

---

## 🏆 Scoring System

- **+1 point** - Every 0.5 seconds
- **+10 points** - Each obstacle passed
- **Level up** - Every 1000 points
- **Speed increase** - With score and level

---

## ⚠️ Troubleshooting

### "pygame not found"
```bash
pip3 install pygame
```

### "Permission denied" (Mac/Linux)
```bash
chmod +x racing_game.py
python3 racing_game.py
```

### Game too fast/slow?
Edit `racing_game.py`, line 31:
```python
FPS = 60  # Change to 30 (slower) or 90 (faster)
```

### Want more obstacles?
Edit `racing_game.py`, line 39:
```python
OBSTACLE_SPAWN_RATE = 40  # Lower = more obstacles
```

---

## 🎨 Customization Ideas

### Change Colors
Edit lines 23-28 in `racing_game.py`:
```python
WHITE = (255, 255, 255)
RED = (255, 0, 0)
# Add your own colors!
```

### Change Car Size
Edit lines 35-36:
```python
CAR_WIDTH = 50   # Make bigger/smaller
CAR_HEIGHT = 80
```

### Change Initial Speed
Edit line 38:
```python
INITIAL_SPEED = 5  # Start slower (3) or faster (8)
```

---

## 💡 Next Steps

1. ✅ **Play the game** - Try to beat high score!
2. 📊 **Add sounds** - Follow SOUND_SETUP.md (optional)
3. 🎨 **Customize** - Change colors, speeds, etc.
4. 🤝 **Share** - Challenge friends to beat your score!

---

## 🐛 Common Issues

**Q: Can I play without sounds?**
A: Yes! Game works perfectly without sounds.

**Q: How do I beat my high score?**
A: Stay alive longer, avoid obstacles. High score is saved automatically!

**Q: Can I change difficulty?**
A: Yes! Edit INITIAL_SPEED, MAX_SPEED, and OBSTACLE_SPAWN_RATE in the code.

**Q: Game crashes on start?**
A: Make sure pygame is installed: `pip3 install pygame`

---

## 📞 Need Help?

1. Read README.md for detailed info
2. Check SOUND_SETUP.md for sound issues
3. Look at code comments (they explain everything!)

---

## 🎉 Ready to Play?

```bash
python3 racing_game.py
```

**Good luck! Try to score 10,000+ points!** 🏆

---

Made with ❤️ in Python
